import csv
import re
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from orders.forms import CustomerForm
from orders.models import Customer


def capitalize_name(value):
    # Unlike str.title(), keep letters after Uzbek apostrophes lowercase.
    value = " ".join(value.split()).lower()
    return re.sub(r"(^|[\s-])([^\W\d_])", lambda m: m[1] + m[2].upper(), value)


class Command(BaseCommand):
    help = "CSV dagi ism va telefonlarni tekshirib, mijoz sifatida import qilish."

    def add_arguments(self, parser):
        parser.add_argument("path", type=Path)
        parser.add_argument("--dry-run", action="store_true", help="Bazaga yozmasdan tekshirish.")

    def handle(self, *args, **options):
        prepared = {}
        try:
            with options["path"].open(encoding="utf-8-sig", newline="") as source:
                for line, row in enumerate(csv.reader(source), 1):
                    if not any(cell.strip() for cell in row):
                        continue
                    if len(row) != 2:
                        raise CommandError(f"{line}-qatorda 2 ta ustun bo‘lishi kerak.")
                    name = capitalize_name(row[0])
                    digits = re.sub(r"[\s()+-]", "", row[1])
                    phone = "+" + digits
                    form = CustomerForm({"name": name, "phone": phone})
                    if not form.is_valid():
                        raise CommandError(f"{line}-qatorda noto‘g‘ri ism yoki telefon. Import bajarilmadi.")
                    values = form.cleaned_data
                    if phone in prepared and prepared[phone] != values["name"]:
                        raise CommandError(f"{line}-qatordagi telefon boshqa ism bilan takrorlangan.")
                    prepared[phone] = values["name"]
        except (OSError, UnicodeError, csv.Error) as exc:
            raise CommandError(f"CSV faylni o‘qib bo‘lmadi: {type(exc).__name__}") from exc
        if not prepared:
            raise CommandError("CSV faylda mijozlar topilmadi.")

        counts = {"created": 0, "updated": 0, "unchanged": 0}
        with transaction.atomic():
            for phone, name in prepared.items():
                customer = Customer.objects.filter(phone=phone).first()
                if customer is None:
                    counts["created"] += 1
                    if not options["dry_run"]:
                        Customer.objects.create(name=name, phone=phone)
                elif customer.name != name or customer.is_archived:
                    counts["updated"] += 1
                    if not options["dry_run"]:
                        customer.name = name
                        customer.is_archived = False
                        customer.save(update_fields=["name", "is_archived"])
                else:
                    counts["unchanged"] += 1
        prefix = "Tekshiruv" if options["dry_run"] else "Import bajarildi"
        self.stdout.write(self.style.SUCCESS(
            f"{prefix}: jami {len(prepared)}, yangi {counts['created']}, "
            f"yangilangan {counts['updated']}, mavjud {counts['unchanged']}."
        ))
