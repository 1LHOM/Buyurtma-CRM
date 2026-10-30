"""No database schema/data writes during concurrent/preview builds."""
from pathlib import Path
import os
import subprocess
import sys

os.chdir(Path(__file__).resolve().parent.parent)
os.environ["DJANGO_DEBUG"] = "0"
subprocess.run([sys.executable, "manage.py", "check", "--deploy", "--fail-level", "ERROR"], check=True)
subprocess.run([sys.executable, "manage.py", "collectstatic", "--noinput"], check=True)
