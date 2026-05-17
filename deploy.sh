#!/bin/bash
# deploy.sh — usage: ./deploy.sh dev OR ./deploy.sh prod

ENV=${1:-dev}

if [ "$ENV" != "dev" ] && [ "$ENV" != "prod" ]; then
  echo "Usage: ./deploy.sh [dev|prod]"
  exit 1
fi

echo "🚀 Deploying to $ENV..."

# Pick the right config
if [ "$ENV" == "dev" ]; then
  CONFIG_FILE="config.dev.js"
  FIREBASE_PROJECT="dev"
else
  CONFIG_FILE="config.prod.js"
  FIREBASE_PROJECT="default"
fi

# Inject config into index.html
python3 - << PYEOF
import re

config_file = "$CONFIG_FILE"
config = open(f"configs/{config_file}").read().strip()

with open("public/index.html") as f:
    html = f.read()

html = re.sub(
    r'const firebaseConfig = \{[^}]+\};',
    config,
    html,
    flags=re.DOTALL
)

with open("public/index.html", "w") as f:
    f.write(html)

print(f"✅ Injected {config_file}")
PYEOF

# Deploy to the right Firebase project
firebase use $FIREBASE_PROJECT
firebase deploy

echo "✅ Done! Deployed to $ENV"
