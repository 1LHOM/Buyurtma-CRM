# Xizmat paneli — Buyurtmalar

Vercel’dagi `buyurtma-crm.vercel.app` uchun xavfsizlik sozlamalari va deploy: [VERCEL_DEPLOYMENT.md](VERCEL_DEPLOYMENT.md). Standart `DEBUG=False`; mahalliy HTTP uchun `./start.ps1` ishlating, panelga staff hisobi bilan kiring.

Production uchun Docker, PostgreSQL, Gunicorn, WhiteNoise va Caddy konfiguratsiyalari qo‘shilgan. Server/domenni sozlash, mavjud ma’lumotlarni ko‘chirish va zaxiralash: [DEPLOYMENT.md](DEPLOYMENT.md).

Django 5.2 va SQLite asosida kompyuter xizmati hamda chop etish markazi uchun buyurtmalarni qabul qilish va boshqarish sayti. Dizayn taqdim etilgan suratga mos: chap menyu, ko‘rsatkichlar, buyurtmalar jadvali, yaqin muddatlar va o‘ng tomonda buyurtma formasi.

## Ishga tushirish

Python 3.12 yoki yangiroq versiya kerak. Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe scripts/init_env.py
.venv\Scripts\python.exe manage.py migrate
.venv\Scripts\python.exe manage.py seed_demo
.venv\Scripts\python.exe manage.py runserver --settings=config.settings_local
```

Brauzerda **http://127.0.0.1:8000/** manzilini oching.

Tayyor muhitda `./start.ps1` yoki `.venv\Scripts\python.exe manage.py runserver --settings=config.settings_local` kifoya. Boshqa port: `./start.ps1 -Port 8001`.

## Alohida muhit: `.venv` va `.env`

`.venv` — loyiha uchun alohida Python va paketlar muhiti; `.env` — Django sozlamalari va maxfiy kalit saqlanadigan fayl. Ikkalasi ham ushbu loyiha papkasida tayyorlangan va Git’ga qo‘shilmaydi. `.venv` global Python paketlaridan ajratilgan.

PowerShell’da virtual muhitni faollashtirish:

```powershell
.\.venv\Scripts\Activate.ps1
python manage.py runserver 127.0.0.1:8001 --settings=config.settings_local
# Ish tugagach:
deactivate
```

Faollashtirish shart emas: `.venv\Scripts\python.exe` orqali barcha buyruqlar aynan shu muhitda bajariladi. PowerShell faollashtirish skriptini cheklasa, `.venv\Scripts\python.exe manage.py runserver --settings=config.settings_local 127.0.0.1:8001` yoki `./start.ps1 -Port 8001` dan foydalaning.

`scripts/init_env.py` `.env.example` dan `.env` yaratadi va maxfiy kalitni o‘rnatadi. Mavjud `.env` qayta yozilmaydi. Avvalgi `.secret_key` mavjud bo‘lsa, uning qiymati saqlanadi, shu sabab administrator sessiyasi saqlanib qoladi. `.env.example` faqat ochiq namuna; unda haqiqiy maxfiy kalit bo‘lmaydi.

`.env` sozlamalarini tahrirlagach, serverni qayta ishga tushiring. Django faylni loyiha papkasidan avtomatik yuklaydi; terminal yoki hostingda belgilangan muhit o‘zgaruvchilari `.env` qiymatlaridan ustun turadi. Standart va mahalliy HTTP profilida login majburiy. Vercel’da DEBUG va login himoyasini eski env qiymatlari orqali o‘chirib bo‘lmaydi. Administrator paroli bazada xeshlangan holda saqlanadi, `.env` fayliga yozilmaydi.

`seed_demo` 6 ta xizmat va 13 ta namunaviy buyurtma yaratadi. Sanalar ishga tushirilgan kunga nisbatan belgilanadi. Buyurtmalar mavjud bo‘lsa, ularni o‘zgartirmaydi. Haqiqiy, bo‘sh bazadan boshlash uchun `seed_demo` o‘rniga Django admin orqali xizmatlarni kiriting. Namunaviy ma’lumotlar bilan mavjud mahalliy baza sinov uchun tayyor.

## Imkoniyatlar

- Buyurtma yaratish, tahrirlash, yakunlash va tasdiq bilan o‘chirish.
- Xizmat nomini qo‘lda kiritish va 20 ta ikonkadan birini tanlash. Jadvalda xizmat nomi katta harflarda, mijoz ismi uning tagida, ikonka esa chapda ko‘rinadi. Nom va ikonka buyurtmaga alohida saqlanadi; bir buyurtmani tahrirlash boshqalariga ta’sir qilmaydi.
- Jadvalning “Holati” ustunida dropdown orqali holatni darhol almashtirish va “Yakunlash” tugmasi bilan yakunlash. Faqat holat yangilanadi; mijoz, narx va to‘lov ma’lumotlari o‘zgarmaydi. Yakunlangan buyurtmalar “Barchasi” bo‘limida ko‘rinadi.
- Mijoz, telefon, xizmat va buyurtma raqami bo‘yicha qidirish.
- Holat va xizmat filtrlari, faol/kelajakdagi/barcha buyurtmalar, muddat bo‘yicha saralash, sahifalash.
- Buyurtma yaratilayotganda boshlang‘ich to‘lov va keyin qisman/to‘liq to‘lovlar qo‘shish; qolgan qarz va to‘lov sanasini saqlash.
- “To‘lovlar tarixi” tugmasida har bir to‘lovning sanasi, soat-daqiqa-soniyasi, summasi va o‘sha paytdagi jami to‘langan summa ko‘rinadi. Sanalar Toshkent vaqti bilan ko‘rsatiladi. Yangi to‘lov saqlanganda tarix yangilanadi; buyurtma ma’lumotlarini tahrirlash avvalgi to‘lov sanalarini o‘zgartirmaydi.
- Bugungi ishlar, jarayondagi va rejalashtirilgan buyurtmalar, bugungi tushum.
- Mijozlar bazasi; bir xil telefon raqami uchun mijoz qayta yaratilmaydi. Mavjud raqam bilan ismni o‘zgartirish mijozning barcha buyurtmalaridagi ismni yangilaydi.
- Mijozlar bo‘limida “Mijoz qo‘shish” orqali buyurtmasiz ham yangi mijoz saqlash. Mijoz ismi bosilganda uning barcha xizmatlari, jumladan yakunlangan buyurtmalar, narx, muddat, holat va to‘lov ma’lumotlari ochiladi.
- Mijozlar jadval ko‘rinishida: ism, telefon, buyurtmalar soni, umumiy qiymat va tahrirlash/o‘chirish amallari. Ism bosilganda xizmatlar tarixi ochiladi. O‘chirish tasdiq bilan mijozni arxivlaydi; buyurtmalar saqlanadi. Admin panelida “Arxivlangan” belgisini olib tashlab yoki shu telefon bilan mijozni qayta qo‘shib tiklash mumkin.
- Oylar orasida o‘tish mumkin bo‘lgan buyurtmalar taqvimi.
- Hisobot, xizmatlar tahlili va Excel’da ochiladigan UTF-8 CSV eksport.
- Muddatlar bo‘yicha bildirishnomalar, mobil ekranlarga mos ko‘rinish.
- Responsiv joylashuv: 1280 px dan keng desktopda buyurtma formasi o‘ngda, torroq ekranlarda jadval ostida; 900 px dan tor ekranlarda buyurtma ma’lumotlari yorliqlar bilan pastma-past ko‘rinadi. Barcha ustunlar va amallar gorizontal scrollsiz ochiladi. Uzun xizmat nomlari satrga bo‘linadi, 768–1439 px kenglikda yon menyu ikonkalarga ixchamlashadi.
- Django admin, server validatsiyasi va CSRF himoyasi.

Ko‘rsatkichlar bazadagi ma’lumotlardan hisoblanadi. “Bugungi ishlar” — muddati bugun bo‘lgan barcha buyurtmalar, “Bugungi tushum” — Toshkent sanasi bo‘yicha bugun qabul qilingan to‘lovlar summasi. Qisman to‘lovlar alohida qayd etiladi: bugungi tushum bugungi to‘lov yozuvlaridan hisoblanadi. Jadvalda to‘langan summa va qolgan qarz ko‘rinadi. To‘lov tugmasi orqali qo‘shimcha summa yoki qolgan qarzni to‘liq kiritish mumkin; summa qarzdan oshsa, saqlanmaydi. Takror yuborilgan bir xil to‘lov so‘rovi qayta hisoblanmaydi. CSV hisobot barcha davrni qamrab oladi. Qidiruv va filtrlar joriy jadvalda, serverdan yuklangan ma’lumotlar ustida ishlaydi. Har bir o‘zgartirishdan so‘ng ma’lumotlar yangilanadi; boshqa brauzerdagi o‘zgarishlar uchun sahifani yangilang.

## Administrator hisobi

```powershell
.venv\Scripts\python.exe manage.py createsuperuser
```

Admin: **http://127.0.0.1:8000/admin/**. Login: **http://127.0.0.1:8000/kirish/**.

Mahalliy ishlab chiqishda panel to‘g‘ridan-to‘g‘ri ochiladi. Mahalliy ishlatishda ham loginni majburiy qilish:

```powershell
$env:DJANGO_REQUIRE_LOGIN = '1'
.venv\Scripts\python.exe manage.py runserver --settings=config.settings_local
```

Panelga kirish uchun hisobda `is_staff` belgisi bo‘lishi kerak.

## Tekshirish

```powershell
.venv\Scripts\python.exe manage.py check
.venv\Scripts\python.exe manage.py test
node --check static/app.js
```

Sinovlar CRUD, validatsiya, mijozni qayta ishlatish, to‘lov sanasi, CSRF, xodimlar ruxsati va CSV formula himoyasini tekshiradi. Testlar alohida vaqtinchalik bazada ishlaydi.

## Serverga joylash

Bu haqiqiy Python/Django loyihasi. Python WSGI/ASGI qo‘llaydigan hostingga joylashtiring. Sites’ning Cloudflare Worker muhiti Django/Python serverini ishga tushirmaydi; shu sabab loyiha mahalliy tayyorlangan va Sites’ga deploy qilinmagan.

Muhit o‘zgaruvchilari:

| O‘zgaruvchi | Vazifasi |
| --- | --- |
| `DJANGO_DEBUG=0` | Production sozlamalari va majburiy loginni yoqadi |
| `DJANGO_SECRET_KEY` | Kuchli, maxfiy kalit; productionda majburiy |
| `DJANGO_ALLOWED_HOSTS` | Domenlar, vergul bilan, masalan `example.uz,www.example.uz` |
| `DJANGO_REQUIRE_LOGIN=1` | Panel/API’ni faqat xodimlar uchun ochadi |

HTTPS’ni sozlang, `collectstatic` bajaring, statik fayllarni web server orqali xizmat qiling va WSGI/ASGI server ishlating. `runserver` mahalliy rivojlantirish uchun. `DJANGO_DEBUG=0` holatida HTTPS redirect va secure cookie sozlamalari avtomatik yoqiladi. Production xavfsizlik tekshiruvi: `manage.py check --deploy`. SQLite kichik bitta markaz uchun mos; katta hajmda PostgreSQL’ga o‘tish mumkin. `db.sqlite3` faylini muntazam zaxiralang.

## Tuzilishi

```text
config/                 Django sozlamalari, WSGI/ASGI, URL
orders/                 Modellar, validatsiya, API, admin, sinovlar
orders/migrations/      Baza migratsiyalari
orders/management/      Namunaviy ma’lumot qo‘shish buyrug‘i
templates/              Asosiy sahifa va login
static/                 CSS, JavaScript, favicon
scripts/init_env.py     Maxfiy sozlamalarni bir marta tayyorlash
.env.example            Muhit sozlamalarining ochiq namunasi
start.ps1               Mahalliy ishga tushirish
```

Texnik manba: [Django rasmiy hujjatlari — deployment](https://docs.djangoproject.com/en/5.2/howto/deployment/).
