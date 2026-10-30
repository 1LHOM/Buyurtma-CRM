"""Consistent fixture for migration into a NEW, empty production database."""
from datetime import datetime, timezone
import os
from pathlib import Path
from itertools import chain

from django.apps import apps
from django.conf import settings
from django.core import serializers
from django.core.serializers.json import DjangoJSONEncoder
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction


class TransferEncoder(DjangoJSONEncoder):
    def default(self, value):
        if isinstance(value, datetime):
            # Django's standard encoder truncates timestamps to milliseconds.
            return value.isoformat(timespec="microseconds")
        return super().default(value)


class Command(BaseCommand):
    help = "Mijozlar, xizmatlar, buyurtmalar, to‘lovlar va foydalanuvchilarni maxfiy JSON faylga eksport qilish."

    def add_arguments(self, parser):
        parser.add_argument("--output", help="Yangi fayl yo‘li; mavjud fayl qayta yozilmaydi.")

    def handle(self, *args, **options):
        directory = settings.BASE_DIR / "backups"
        directory.mkdir(mode=0o700, exist_ok=True)
        path = Path(options["output"]) if options["output"] else directory / f"transfer-{datetime.now(timezone.utc):%Y%m%dT%H%M%S%fZ}.json"
        try:
            descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        except OSError as error:
            raise CommandError(f"Yangi eksport faylini yaratib bo‘lmadi: {error}") from error
        try:
            with os.fdopen(descriptor, "w", encoding="utf-8") as output:
                with transaction.atomic():
                    models = chain(apps.get_app_config("orders").get_models(),
                                   (model for model in apps.get_app_config("auth").get_models()
                                    if model._meta.model_name != "permission"))
                    objects = chain.from_iterable(model._default_manager.order_by("pk").iterator() for model in models)
                    serializers.serialize("json", objects, stream=output, use_natural_foreign_keys=True,
                                          indent=2, cls=TransferEncoder)
        except Exception:
            path.unlink(missing_ok=True)
            raise
        self.stdout.write(f"Eksport: {path.resolve()}")
