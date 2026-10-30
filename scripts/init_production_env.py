"""Create a private deployment env without reading/changing local credentials."""
import os
from pathlib import Path
import secrets

root = Path(__file__).resolve().parent.parent
target = root / ".env.production"
if target.exists():
    print(".env.production mavjud; qayta yozilmadi.")
else:
    content = (root / ".env.production.example").read_text(encoding="utf-8")
    content = content.replace("DJANGO_SECRET_KEY=\n", f"DJANGO_SECRET_KEY={secrets.token_urlsafe(64)}\n")
    content = content.replace("POSTGRES_PASSWORD=\n", f"POSTGRES_PASSWORD={secrets.token_urlsafe(48)}\n")
    descriptor = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(descriptor, "w", encoding="utf-8", newline="\n") as output:
        output.write(content)
    print(".env.production yaratildi. APP_DOMAIN, ALLOWED_HOSTS, CSRF va ACME_EMAIL ni tahrirlang.")
