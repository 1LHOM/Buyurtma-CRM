"""Container startup; schema migrations are a separate release step."""
import os
from pathlib import Path
import subprocess
import sys

os.chdir(Path(__file__).resolve().parent.parent)
if os.environ.get("DJANGO_DEBUG") != "0":
    raise SystemExit("Production server requires DJANGO_DEBUG=0")
for command in (
    [sys.executable, "manage.py", "check", "--deploy", "--fail-level", "ERROR"],
    [sys.executable, "manage.py", "migrate", "--check"],
    [sys.executable, "manage.py", "collectstatic", "--noinput"],
):
    subprocess.run(command, check=True)
os.execvp("gunicorn", ["gunicorn", "config.wsgi:application", "--config", "gunicorn.conf.py"])
