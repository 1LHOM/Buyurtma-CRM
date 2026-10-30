#!/usr/bin/env bash
# Run from cron or manually: bash deploy/backup.sh
set -euo pipefail
umask 077
cd "$(dirname "$0")/.."
mkdir -p backups
destination="backups/postgres-$(date -u +%Y%m%dT%H%M%SZ)-$$.dump"
temporary=$(mktemp backups/.postgres-XXXXXX)
trap 'rm -f -- "$temporary"' EXIT
docker compose --env-file .env.production exec -T db \
    sh -c 'exec pg_dump -U "$POSTGRES_USER" -d "$POSTGRES_DB" --format=custom --no-owner' > "$temporary"
test -s "$temporary"
mv -- "$temporary" "$destination"
printf 'Backup: %s\n' "$destination"
