#!/bin/bash

SRC="/Users/nishanhegde/Desktop/claude/AI_engineer_roadmap/progress/Nishan Hegde.json"
DEST="/Users/nishanhegde/ai-engineer/Nishan Hegde.json"
REPO="/Users/nishanhegde/ai-engineer"

cp "$SRC" "$DEST"
cd "$REPO"
git add "Nishan Hegde.json"
git diff --cached --quiet && exit 0  # no changes, skip commit
git commit -m "Sync Nishan Hegde progress profile"
git push
