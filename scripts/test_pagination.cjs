const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const source = fs.readFileSync(require('node:path').join(__dirname, '../static/app.js'), 'utf8');
const functions = source.slice(source.indexOf('function filteredOrders()'), source.indexOf('function renderUpcoming()'));
const handlers = source.slice(source.indexOf('$("#page-prev").onclick'), source.indexOf('$("#show-upcoming").onclick'));
const tabHandler = source.slice(source.indexOf("$$('[data-tab]').forEach"), source.indexOf('$("#sort-deadline").addEventListener'));

function setup(count = 35) {
  const elements = new Map();
  const $ = key => {
    if (!elements.has(key)) elements.set(key, {handlers: {}, reportValidity: () => true,
      addEventListener(type, fn) {this.handlers[type] = fn;}});
    return elements.get(key);
  };
  const context = vm.createContext({$, $$: () => [], esc: String, money: String, dateLabel: String,
    icon: () => '', customerCell: () => '', statusControls: () => '', paymentCell: () => '',
    empty: () => 'Empty', clearFilters: () => {}, renderUpcoming: () => {}});
  vm.runInContext(source.match(/^const state = .*$/m)[0] + '\n' + functions + '\n' + handlers, context);
  context.fixture = Array.from({length: count}, (_, i) => ({id: i + 1, number: 1048 + i,
    name: `Mijoz ${i + 1}`, phone: '', service: 'Test', service_id: i < 3 ? 2 : 1,
    note: '', deadline: '2026-11-01T16:00', price: 100000, status: 'received'}));
  vm.runInContext('state.orders = fixture; renderOrders();', context);
  const ids = () => [...$('#orders-body').innerHTML.matchAll(/data-edit="(\d+)"/g)].map(m => Number(m[1]));
  const run = code => vm.runInContext(code, context);
  return {$, context, run, ids};
}

test('eight records per page and numbered navigation through a partial final page', () => {
  const ui = setup();
  assert.deepEqual(ui.ids(), [1,2,3,4,5,6,7,8]);
  assert.match(ui.$('#pagination-label').textContent, /1–8/);
  assert.equal(ui.$('#page-prev').disabled, true);
  assert.equal(ui.$('#page-jump').max, 5);
  assert.match(ui.$('#page-numbers').innerHTML, /data-order-page="5"/);
  ui.$('#page-last').onclick();
  assert.deepEqual(ui.ids(), [33,34,35]);
  assert.equal(ui.$('#page-last').disabled, true);
  assert.equal(ui.$('#page-next').disabled, true);
  ui.$('#page-prev').onclick();
  assert.deepEqual(ui.ids(), [25,26,27,28,29,30,31,32]);
  ui.$('#page-numbers').handlers.click({target: {closest: () => ({dataset: {orderPage: '2'}})}});
  assert.deepEqual(ui.ids(), [9,10,11,12,13,14,15,16]);
});

test('jump accepts valid page and refuses zero, negative, fractional, and out of range values', () => {
  const ui = setup();
  ui.$('#page-jump').value = '4';
  ui.$('#page-jump-form').handlers.submit({preventDefault() {}});
  assert.equal(ui.ids()[0], 25);
  for (const invalid of [0, -1, 1.5, 6, NaN, Infinity]) {
    ui.context.targetPage = invalid; ui.run('goToOrderPage(targetPage)');
    assert.equal(ui.ids()[0], 25);
  }
});

test('filtered results and record removal bound pages; empty results disable navigation', () => {
  const ui = setup(); ui.$('#page-last').onclick();
  ui.run('state.service = "2"; renderOrders()');
  assert.deepEqual(ui.ids(), [1,2,3]);
  assert.equal(ui.$('#page-jump').max, 1);
  ui.run('state.search = "missing"; renderOrders()');
  assert.deepEqual(ui.ids(), []);
  for (const id of ['#page-prev', '#page-next', '#page-last', '#page-jump', '#page-jump-form button']) {
    assert.equal(ui.$(id).disabled, true, id);
  }
  assert.equal(ui.$('#pagination-label').textContent, '0 ta buyurtma');
});

test('completed tab replaces a conflicting status filter and keeps search and pagination', () => {
  const ui = setup();
  const tab = {dataset: {tab: 'completed'}, addEventListener(type, fn) {this.click = fn;}};
  ui.context.$$ = selector => selector === '[data-tab]' ? [tab] : [];
  ui.run(tabHandler);
  ui.run('state.orders.slice(0, 10).forEach(o => o.status = "completed"); state.status = "progress"; state.pagination = 4;');
  tab.click();
  assert.deepEqual(ui.ids(), [1,2,3,4,5,6,7,8]);
  assert.equal(ui.$('#status-filter').value, 'completed');
  assert.equal(ui.$('#status-filter').disabled, true);
  ui.$('#page-next').onclick();
  assert.deepEqual(ui.ids(), [9,10]);
  ui.run('state.search = "Mijoz 10"; state.pagination = 1; renderOrders();');
  assert.deepEqual(ui.ids(), [10]);
});

test('large lists show a bounded page window including current, first and last', () => {
  const ui = setup(0);
  for (const current of [1,2,3,4,5,50,97,98,99,100]) {
    const numbers = Array.from(ui.run(`orderPageNumbers(${current},100)`));
    const pages = numbers.filter(n => n !== null);
    assert.equal(numbers[0], 1);
    assert.equal(numbers.at(-1), 100);
    assert.ok(pages.includes(current));
    assert.ok(numbers.length <= 7);
    assert.equal(new Set(pages).size, pages.length);
    assert.ok(pages.every((p, i) => i === 0 || p > pages[i - 1]));
  }
});
