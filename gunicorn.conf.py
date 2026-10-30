import os

bind = "0.0.0.0:8000"
workers = int(os.environ.get("WEB_CONCURRENCY", "2"))
worker_class = "sync"
timeout = 60
graceful_timeout = 30
max_requests = 1000
max_requests_jitter = 100
accesslog = "-"
errorlog = "-"
# Do not log query strings or request bodies (may contain personal data).
access_log_format = '%(t)s "%(m)s %(U)s" %(s)s %(L)s'
capture_output = True
forwarded_allow_ips = "*" if os.environ.get("DJANGO_TRUST_PROXY") == "1" else "127.0.0.1"
