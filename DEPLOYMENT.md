# Productionga chiqarish

Bu konfiguratsiya Linux VPS yoki Linux Docker serveriga mo‘ljallangan. Mahalliy `.env` va SQLite o‘z holicha qoladi. Production: Caddy (HTTPS) → Gunicorn/Django + WhiteNoise → PostgreSQL 17. Tashqariga faqat 80/443 portlari ochiladi; baza va Gunicorn uchun public port yo‘q. Konteynerlar qayta ishga tushganda PostgreSQL va TLS sertifikatlari named volume’da saqlanadi.

## 1. Server va domen

Serverda Docker Engine va Compose v2 kerak. Domenning A yozuvini server IP manziliga yo‘naltiring; AAAA bo‘lsa, IPv6 ham shu serverga ishlashi kerak. Firewall’da 80/443 va o‘zingizning SSH portingizga ruxsat bering. Loyiha manbalarini serverga ko‘chiring; `.venv`, `.env`, `.secret_key`, `db.sqlite3`, `backups` va `preview` ni image’ga qo‘shmang (`.dockerignore` tayyor).

Serverda loyiha papkasida:

```bash
# Hostda Python 3 bo‘lsa:
python3 scripts/init_production_env.py
# Hostda Python bo‘lmasa, yuqoridagi buyruq o‘rniga:
# docker run --rm --user "$(id -u):$(id -g)" -v "$PWD:/app" -w /app python:3.12-slim-bookworm python scripts/init_production_env.py
chmod 600 .env.production
```

Skript mahalliy kalitlarni o‘qimaydi va mavjud faylni qayta yozmaydi. `.env.production` ichida quyidagilarni haqiqiy qiymatlarga almashtiring:

```dotenv
APP_DOMAIN=buyurtmalar.sizning-domeningiz.uz
ACME_EMAIL=sizning-emailingiz@example.uz
DJANGO_ALLOWED_HOSTS=buyurtmalar.sizning-domeningiz.uz
DJANGO_CSRF_TRUSTED_ORIGINS=https://buyurtmalar.sizning-domeningiz.uz
```

Skript `DJANGO_SECRET_KEY` va `POSTGRES_PASSWORD` uchun alohida tasodifiy qiymatlar yaratadi. Ularni yubormang va Git’ga qo‘shmang. `APP_DOMAIN` bitta asosiy domen; sxema, port yoki `/` yozilmaydi. Qolgan production qiymatlarini namunadagidek qoldiring. Barcha Compose buyruqlarida **`--env-file .env.production`** majburiy; Compose mahalliy `.env` ni ishlatmasligi kerak. `docker compose config` maxfiy qiymatlarni chiqarishi mumkin; tekshirish uchun `config --quiet` ishlating.

## 2. Build va bazani tayyorlash

```bash
docker compose --env-file .env.production config --quiet
docker compose --env-file .env.production build --pull
docker compose --env-file .env.production run --rm migrate
```

Shu bosqichda web hali ochilmaydi. Mavjud ma’lumotlar ko‘chirilsa, keyingi bo‘limni bajaring. Yangi bo‘sh baza uchun administrator yarating:

```bash
docker compose --env-file .env.production run --rm web python manage.py createsuperuser
```

## 3. Hozirgi ma’lumotlarni saqlab ko‘chirish

Mavjud mijozlar, buyurtmalar, to‘lov tarixi va foydalanuvchilarni ko‘chirish uchun Windows’dagi loyiha papkasida quyidagilarni bajaring. Eksport oldidan buyurtma kiritish/tahrirlashni vaqtincha to‘xtating; ko‘chirish tugamaguncha mahalliy saytda yangi o‘zgarish kiritmang.

```powershell
.venv\Scripts\python.exe scripts/backup_sqlite.py
.venv\Scripts\python.exe manage.py export_production
```

`backups/local-*.sqlite3` — tekshirilgan to‘liq zaxira; uni mahalliy va serverdan tashqarida saqlang. `backups/transfer-*.json` — PostgreSQL uchun eksport. Unda shaxsiy ma’lumot va parollarning xeshlari bor. SSH/SCP orqali serverga **`backups/transfer.json`** sifatida xavfsiz ko‘chiring. Misol:

```powershell
scp "backups/transfer-ANIQ_FAYL_NOMI.json" foydalanuvchi@SERVER_IP:/srv/buyurtmalar/backups/transfer.json
```

Serverdagi manzil haqiqiy loyiha papkangizga mos bo‘lsin; `backups` papkasini avval yarating va huquqini 700 qiling. Importni faqat migratsiyalari qo‘llangan **yangi bo‘sh bazaga**, administrator yaratishdan oldin bajaring:

```bash
chmod 600 backups/transfer.json
docker compose --env-file .env.production run --rm -T web python manage.py loaddata --format=json - < backups/transfer.json
```

Mijoz/buyurtma/to‘lov ID’lari, summalar, sanalar va mavjud administrator hisobi saqlanadi. Sessiyalar ko‘chmaydi; qayta login qilinadi. `seed_demo` ni productionda bajarmang. Ikki serverga parallel buyurtma kiritmang.

## 4. Ishga tushirish va tekshirish

```bash
docker compose --env-file .env.production up -d
docker compose --env-file .env.production ps
docker compose --env-file .env.production logs --tail=100 web proxy
curl --fail https://buyurtmalar.sizning-domeningiz.uz/healthz/
```

`healthz` bazaga ulanishni tekshiradi va faqat `{"status":"ok"}` qaytaradi. Caddy haqiqiy domen va ochiq 80/443 portlari orqali avtomatik TLS sertifikati oladi. Gunicorn boshlanishida Django deploy tekshiruvi, qo‘llanmagan migratsiyalar tekshiruvi va `collectstatic` bajariladi. Faqat staff hisoblari panel, API va CSV’ni ochishi mumkin; productionda `DJANGO_REQUIRE_LOGIN=0` ham bu himoyani o‘chirmaydi.

Brauzerda `/kirish/` va `/admin/` ni tekshiring: login, mijoz yaratish/tahrirlash, buyurtma va qisman to‘lov qo‘shish, to‘lovlar tarixi, holat almashtirish va hisobot. Mavjud mijoz/buyurtma/to‘lov soni hamda summalarni mahalliy baza bilan solishtiring. HTTP HTTPS’ga o‘tishi va logoutdan keyin ma’lumot ochilmasligini tekshiring. Keyin jamoa faqat yangi domen orqali ishlasin.

Standart HSTS faqat asosiy domenga qo‘llanadi. `check --deploy` dagi `security.W005` va `security.W021` barcha subdomenlarni qamrab olish/preload haqida: barcha subdomenlarning HTTPS tayyorligi tasdiqlanmaguncha bu ikki parametr ataylab `0`. Tayyor bo‘lsa `DJANGO_HSTS_INCLUDE_SUBDOMAINS=1` va `DJANGO_HSTS_PRELOAD=1` qilib, konteynerlarni qayta yarating. Preload sarlavhasi brauzer ro‘yxatiga avtomatik ro‘yxatdan o‘tkazmaydi.

`DJANGO_TRUST_PROXY=1` faqat shu yopiq Caddy → Gunicorn tarmog‘i uchun. Caddy `X-Forwarded-Proto` ni almashtiradi. Gunicorn’ni to‘g‘ridan-to‘g‘ri internetga ochmang. Boshqa hostingda shu ishonch chegarasini moslang.

## 5. Zaxiralash, tiklash va yangilash

Serverda:

```bash
bash deploy/backup.sh
```

Skript custom formatdagi `backups/postgres-*.dump` yaratadi, xatoda yarim fayl qoldirmaydi. Avtomatik bajarish uchun server cron’iga, masalan, `0 2 * * * cd /srv/buyurtmalar && bash deploy/backup.sh` qo‘shing (server vaqti). Nusxalarni boshqa qurilma/saqlashga ham ko‘chiring; saqlash muddatini tanlang. Volume backup o‘rnini bosmaydi. `.env.production` va TLS volume’larini ham xavfsiz zaxiralang. **`docker compose down -v` bazani va sertifikat volume’larini o‘chiradi; uni oddiy yangilashda ishlatmang.**

Tiklashni avval alohida staging bazada sinang. Quyidagi buyruq tanlangan bazaning mavjud jadvallarini zaxiradagi holatga almashtiradi; faqat tiklash kerak bo‘lganda, to‘g‘ri server va nusxa tanlanganidan so‘ng bajaring:

```bash
docker compose --env-file .env.production stop proxy web
docker compose --env-file .env.production exec -T db sh -c 'exec pg_restore --clean --if-exists --no-owner -U "$POSTGRES_USER" -d "$POSTGRES_DB"' < backups/ANIQ_ZAXIRA.dump
docker compose --env-file .env.production up -d
```

Har yangilash oldidan:

```bash
bash deploy/backup.sh
docker compose --env-file .env.production stop proxy web
# Yangi kodni shu yerda joylashtiring.
docker compose --env-file .env.production build --pull
docker compose --env-file .env.production run --rm migrate
docker compose --env-file .env.production up -d --force-recreate web proxy
```

Kod rollback’i sxema rollback’i bilan bir xil emas. Migratsiya mos kelmasa, oldingi kod/image va o‘sha versiyaga mos baza zaxirasini birgalikda tiklang. Production parolini `.env.production` da almashtirish mavjud PostgreSQL foydalanuvchisi parolini avtomatik o‘zgartirmaydi; uni PostgreSQL ichida ham moslab almashtiring.

## Sinov holati

Windows’da Django funksional testlari, production sozlamalari/HTTPS/autentifikatsiya/readiness testlari, `collectstatic`, migratsiya mosligi va paket mosligi tekshiriladi. Qo‘lda takrorlash: `python manage.py collectstatic --noinput`, `python manage.py test`, `python scripts/verify_production.py` (oxirgi skript vaqtinchalik production sozlamalari bilan faqat o‘qiydi, `.env` ni o‘zgartirmaydi). GitHub Actions konfiguratsiyasi Linux’da SQLite va PostgreSQL uchun testlar, qat’iy deploy tekshiruvi va Docker/Gunicorn/PostgreSQL health-check sinovini bajarishga tayyor. Repozitoriy GitHub’ga joylashtirilgach workflow ishlaydi. Docker yo‘q muhitda konteyner build, haqiqiy PostgreSQL, Gunicorn va avtomatik TLS sinovdan o‘tgan deb hisoblanmaydi; serverda yuqoridagi smoke testlar yakunlanishi kerak.

Manbalar: [Django deployment checklist](https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/), [WhiteNoise](https://whitenoise.readthedocs.io/en/stable/django.html), [Gunicorn](https://gunicorn.org/reference/settings/), [Caddy reverse proxy](https://caddyserver.com/docs/caddyfile/directives/reverse_proxy), [Compose startup order](https://docs.docker.com/compose/how-tos/startup-order/).
