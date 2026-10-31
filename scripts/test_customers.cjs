// Exercise the real customer renderer without a browser or production records.
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const source = fs.readFileSync(require('node:path').join(__dirname, '../static/app.js'), 'utf8');
const renderer = source.slice(source.indexOf('function renderCustomers()'), source.indexOf('function showCustomerHistory('));

function setup() {
  const elements = new Map();
  const $ = key => {
    if (!elements.has(key)) elements.set(key, {style: {}, handlers: {}, addEventListener(type, fn) {this.handlers[type] = fn;}});
    return elements.get(key);
  };
  const state = {customers: [
    {id: 1, name: 'Zarina', phone: '+998901111111'},
    {id: 2, name: 'Azamat', phone: '+998902222222'},
    {id: 3, name: 'Malika', phone: '+998903333333'},
    {id: 4, name: 'Bobur', phone: '+998904444444'},
  ], orders: [
    {customer_id: 1, price: 100000, amount_paid: 40000, status: 'completed'},
    {customer_id: 1, price: 50000, amount_paid: 50000},
    {customer_id: 2, price: 300000, amount_paid: 290000},
    {customer_id: 3, price: 20000, amount_paid: 0},
  ]};
  let exported;
  const context = vm.createContext({state, $, customerSearch: '', customerSort: 'orders-desc', icon: () => '',
    esc: s => s, money: String, empty: title => title,
    downloadCsv: (name, rows) => {exported = JSON.parse(JSON.stringify(rows));}});
  vm.runInContext(renderer + '\nrenderCustomers();', context);
  const rows = () => [...$('#client-grid').innerHTML.matchAll(/data-customer="(\d+)"/g)].map(m => Number(m[1]));
  const sort = value => $('#client-sort').handlers.change({target: {value}});
  const search = value => $('#client-search').handlers.input({target: {value}});
  const csv = () => {$('#export-clients').handlers.click(); return exported;};
  return {context, $, rows, sort, search, csv, state};
}

test('totals include partial payments, completed unpaid orders, and customers without orders', () => {
  const ui = setup();
  assert.deepEqual(ui.rows(), [1, 2, 3, 4]);
  assert.deepEqual(ui.csv().slice(1), [
    ['Zarina', '+998901111111', 2, 150000, 60000],
    ['Azamat', '+998902222222', 1, 300000, 10000],
    ['Bobur', '+998904444444', 0, 0, 0],
    ['Malika', '+998903333333', 1, 20000, 20000],
  ].sort((a, b) => b[2] - a[2] || a[0].localeCompare(b[0], 'uz')));
});

test('each monetary and alphabetical direction sorts numerically or by Uzbek name', () => {
  const ui = setup();
  for (const [sort, ids] of Object.entries({
    'debt-desc': [1, 3, 2, 4], 'debt-asc': [4, 2, 3, 1],
    'total-desc': [2, 1, 3, 4], 'total-asc': [4, 3, 1, 2],
    'name-asc': [2, 4, 3, 1], 'name-desc': [1, 3, 4, 2],
  })) {ui.sort(sort); assert.deepEqual(ui.rows(), ids, sort);}
});

test('search and CSV follow selected sorting; no matches spans all six columns', () => {
  const ui = setup();
  ui.sort('total-desc'); ui.search('  a  ');
  assert.deepEqual(ui.rows(), [2, 1, 3]);
  assert.deepEqual(ui.csv().slice(1).map(c => c[0]), ['Azamat', 'Zarina', 'Malika']);
  ui.search('not found');
  assert.match(ui.$('#client-grid').innerHTML, /colspan="6"/);
  assert.equal(ui.csv().length, 1);
});

test('payment refresh recalculates debt and keeps the selected sort', () => {
  const ui = setup(); ui.sort('debt-desc');
  ui.state.orders[0].amount_paid = 100000;
  vm.runInContext('renderCustomers()', ui.context);
  assert.deepEqual(ui.rows(), [3, 2, 4, 1]);
  assert.equal(ui.$('#client-sort').value, 'debt-desc');
  assert.equal(ui.csv().find(c => c[0] === 'Zarina')[4], 0);
});
