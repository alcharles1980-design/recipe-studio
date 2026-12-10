# Scheduled jobs registry: everything that runs without anyone watching

Every unattended job is listed here, wherever it runs (GitHub Actions, Cloudflare cron, Supabase pg_cron, Claude scheduled tasks, Hugging Face jobs). A job not listed here does not officially exist.

| Job | Project | Where it runs | Schedule (ET) | Writes / outputs | Feeds used | Alert on failure | Owner doc |
|---|---|---|---|---|---|---|---|
## Rules
- Every job writes a heartbeat (a row or file with a timestamp) and has a matching entry in `data/feeds.yaml`, so `/health` notices when it stops.
- Every failure must reach Albert's phone: a GitHub issue (GitHub mobile app), a Claude push notification, or an email. A silent failure is a bug.
- Times are in ET and must be correct across DST. Note it if the platform cron runs in UTC.
- Changing a live job's schedule or target needs Albert's OK.
