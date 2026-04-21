#!/usr/bin/env bash

set -euo pipefail

curl -s -X POST http://localhost:8000/players \
  -H "Content-Type: application/json" \
  -d '{"username":"alice"}'
echo

curl -s -X POST http://localhost:8000/scores \
  -H "Content-Type: application/json" \
  -d '{"player_id":1,"value":150}'
echo

curl -s http://localhost:8000/leaderboard
echo
