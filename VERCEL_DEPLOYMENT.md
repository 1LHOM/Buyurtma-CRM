# Vercel: buyurtma-crm.vercel.app

Suratdagi xato: domen `ALLOWED_HOSTS` ichida bo‘lmagan, `DEBUG` esa standart holatda `True` edi. Vercel loyihasida muhit o‘zgaruvchilari ham sozlanmagan edi. Tuzatish:

- Vercel’da `DEBUG=False` majburiy; `DJANGO_DEBUG=1` qolib ketsa ham traceback ochilmaydi. Standart qiymat boshqa muhitlarda ham `False`.
- Faqat aniq `buyurtma-crm.vercel.app` domeni va ataylab qo‘shilgan aniq domenlarga ruxsat. `*` yoki `.vercel.app` ishlatilmaydi.
- Hosted muhitda mahalliy `.env` o‘qilmaydi, `.secret_key` yaratilmaydi.
- PostgreSQL `DATABASE_URL` TLS bilan ishlaydi. SQLite yoki `/tmp` ga ko‘chirilgan baza Vercel’da ishlatilmaydi: serverless instansiyalar o‘rtasida ishonchli saqlanmaydi.
- Vercel’ning ishonchli HTTPS/IP headerlari qo‘llanadi; bazada saqlanadigan login limitlari barcha instansiyalar uchun umumiy.

## Vercel’da bir marta sozlash

Project → Settings → Environment Variables → Production. `.env.vercel.example` faqat ochiq namuna.

| Nomi | Qiymati |
| --- | --- |
| `DJANGO_DEBUG` | `0` |
| `DJANGO_REQUIRE_LOGIN` | `1` |
| `DJANGO_ALLOWED_HOSTS` | `buyurtma-crm.vercel.app` |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | `https://buyurtma-crm.vercel.app` |
| `DJANGO_SECRET_KEY` | Kamida 50 belgili yangi tasodifiy maxfiy kalit |
| `DATABASE_URL` | PostgreSQL provayderining TLS ulanish satri, masalan `postgresql://USER:PASSWORD@HOST/DB?sslmode=require` |

Maxfiy qiymatlarni chatga, screenshotga yoki repozitoriyga qo‘ymang. `DJANGO_SECRET_KEY` va `DATABASE_URL` ni Secret/Sensitive sifatida saqlang. `python -c "import secrets; print(secrets.token_urlsafe(64))"` ni **o‘z terminalingizda** bajarib kalit oling va bevosita Vercel’ga kiriting. Vercel Storage/Marketplace orqali mavjud PostgreSQL bazani ulang yoki o‘zingizning provayderingizdan ulanish satrini oling. Yangi provayder hisobi/to‘lov shartlarini hisob egasi tasdiqlaydi.

Preview uchun alohida baza va alohida maxfiy kalit ishlating. Preview domenini faqat kerak bo‘lsa to‘liq nomi bilan `DJANGO_ALLOWED_HOSTS` va HTTPS origin sifatida `DJANGO_CSRF_TRUSTED_ORIGINS` ga qo‘shing. Vercel Deployment Protection’ni yoqilgan holda qoldiring.

## Bazani tayyorlash

`vercel.json` va `pyproject.toml` Django WSGI entrypointni belgilaydi. Build tekshiruv va statik fayllarni yig‘ishni bajaradi; migratsiya, admin yaratish yoki demo ma’lumotni har build/requestda bajarmaydi. Vercel’dagi ishonchli terminal/CI yoki tashqi ulanishga ruxsat berilgan xavfsiz terminaldan, **o‘sha production muhit qiymatlari bilan**:

```bash
python manage.py migrate --noinput
python manage.py migrate --check
# Faqat yangi, bo‘sh bazada va import qilinmagan bo‘lsa:
python manage.py createsuperuser
```

Yangi migratsiyalar orasida `axes` login cheklovlari jadvallari ham bor. Mavjud SQLite mijozlari/buyurtmalar/to‘lovlarini ko‘chirish tartibi [DEPLOYMENT.md](DEPLOYMENT.md) dagi `export_production` orqali bajariladi. Import faqat yangi bazaga qilinadi; mavjud production bazani almashtirmang. Avval zaxira oling, jami yozuvlar va summalarni solishtiring. `seed_demo` ishlatmang.

Muvofiq baza sxemasi va env tayyor bo‘lgach, `main` yangilanishi yoki Redeploy orqali deploy qiling. `/kirish/` ochilishi, `/api/data/` loginsiz 401 qaytarishi, `/healthz/` 200 bo‘lishi va noma’lum host rad etilishini tekshiring. Mijoz, buyurtma va qisman to‘lov amallarini staff hisobida tekshiring. Maxfiy kalit almashganda eski sessiyalar bekor bo‘lishi tabiiy.

## Qo‘shimcha himoyalar

- Login va admin login: bir IP’dan 5 ta xatodan so‘ng 15 daqiqa cheklov, HTTP 429 va `Retry-After`. Parol/CSRF tokenlari loglarda yashiriladi. Zarur bo‘lsa `python manage.py axes_reset_ip ANIQ_IP` bilan ma’lum IP’ni ochish mumkin.
- HTTPS, Secure/HttpOnly/SameSite cookie, 8 soatlik sessiya, brauzer yopilganda sessiyani tugatish.
- CSRF, HTML escaping, CSP (tashqi/inline skriptlar bloklanadi), framing va MIME sniffing himoyasi. Admin inline uslublari uchun CSS `unsafe-inline` qoladi; bu skriptlarga taalluqli emas.
- Shaxsiy HTML/API javoblari `no-store, private`; server xatolari umumiy o‘zbekcha sahifa bilan chiqadi.
- To‘lov request-ID kolliziyasi 500 o‘rniga 409 qaytaradi; admin narxni to‘langan summadan pastga tushira olmaydi.
- HSTS asosiy domenda yoqiladi. `security.W005/W021` subdomen/preload sozlamalarini ataylab yoqmaganimiz uchun qolishi mumkin; boshqa domen egalarini qamrab oladigan `.vercel.app` wildcard yoki preload ishlatmang.

Vercel WAF/Firewall’da hisobingizda mavjud login endpoint limitlarini ham sozlash mumkin. Ma’lum credentiallar oshkor bo‘lgan bo‘lsa, ularni alohida almashtiring; faqat debug traceback sahifasi ko‘ringani barcha kalitlar oshkor bo‘lganini isbotlamaydi.

## Mahalliy HTTP, DEBUG=False

```powershell
.\start.ps1 -Port 8000
```

Bu faqat `127.0.0.1` ga bind qiladi, `config.settings_local` orqali HTTP cookie’larini moslaydi, DEBUG’ni yoqmaydi va login talab qiladi. Vercel `settings_local` bilan ishga tushishni rad etadi. To‘g‘ridan-to‘g‘ri:

```powershell
.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000 --settings=config.settings_local
```

Production konteyner/Vercel standart `config.settings` bilan ishlaydi; mahalliy HTTP istisnolari unga taalluqli emas.

Manbalar: [Django ALLOWED_HOSTS](https://docs.djangoproject.com/en/5.2/ref/settings/#allowed-hosts), [Vercel Django](https://vercel.com/docs/frameworks/full-stack/django), [Vercel request headers](https://vercel.com/docs/headers/request-headers), [django-axes](https://django-axes.readthedocs.io/en/latest/3_usage.html).
