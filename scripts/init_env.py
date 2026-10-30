"""Create a local .env once, preserving the existing development secret."""
import os
import secrets
from pathlib import Path


def main():
    root = Path(__file__).resolve().parent.parent
    destination = root / ".env"
    if destination.exists():
        print(".env allaqachon mavjud; sozlamalar o‘zgartirilmadi.")
        return
    legacy_key = root / ".secret_key"
    secret = os.environ.get("DJANGO_SECRET_KEY") or (
        legacy_key.read_text(encoding="utf-8").strip() if legacy_key.exists() else ""
    ) or secrets.token_urlsafe(64)
    quoted_secret = secret.replace("\\", "\\\\").replace("'", "\\'")
    template = (root / ".env.example").read_text(encoding="utf-8")
    content = template.replace("DJANGO_SECRET_KEY=", f"DJANGO_SECRET_KEY='{quoted_secret}'", 1)
    # Exclusive creation never overwrites a file created by another process.
    try:
        with destination.open("x", encoding="utf-8", newline="\n") as output:
            output.write(content)
    except FileExistsError:
        print(".env allaqachon mavjud; sozlamalar o‘zgartirilmadi.")
        return
    print(".env yaratildi. Maxfiy kalit konsolga chiqarilmadi.")


if __name__ == "__main__":
    main()
