#!/usr/bin/env bash
set -e

# Change to the dashboard directory
cd /root/trend_dashboard || exit 1

# Pull latest remote changes
git pull

# Regenerate trends.json
python3 - << PY
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))
import app
app.fetch_trends()
PY

# Commit only if trends.json changed
if git diff --quiet trends.json; then
  echo "No changes to commit."
else
  TS=$(date +%Y%m%d%H%M%S)
  git add trends.json
  git commit -m "trends-update-$TS"
  git push
fi