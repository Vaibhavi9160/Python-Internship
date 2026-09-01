#!/usr/bin/env sh
set -eu

: "${PGHOST:=db}"
: "${PGPORT:=5432}"
: "${PGUSER:?PGUSER is required}"
: "${PGPASSWORD:?PGPASSWORD is required}"
: "${PGDATABASE:?PGDATABASE is required}"

backup_dir=${BACKUP_DIR:-/backup}
mkdir -p "$backup_dir"
backup_file="$backup_dir/${PGDATABASE}-$(date -u +%Y%m%dT%H%M%SZ).sql.gz"

pg_dump --format=plain | gzip > "$backup_file"
printf 'Created %s\n' "$backup_file"
