#!/bin/sh
# serve.sh start|stop <reach|locus|visibility> <worktree>
# One memory-capped dev server as a systemd user unit, every worker URL a dead address, rule zero checked.
set -eu
cmd=$1; product=$2; repo=${3:-$PWD}
case $product in
  reach) app=apps/reach-web; port=3001;;
  locus) app=apps/locus-web; port=4500;;
  visibility) app=apps/locus-visibility; port=3007;;
  *) echo "product must be reach, locus or visibility" >&2; exit 2;;
esac
unit=walk-$product-dev
if [ "$cmd" = stop ]; then systemctl --user stop "$unit" 2>/dev/null || true; echo "stopped $unit"; exit 0; fi
# Cap: 10G by default; WALK_MEM_GB=12..14 for a big branch (Jivesh, 2026-12-16).
mem_gb=${WALK_MEM_GB:-10}
[ "$mem_gb" -ge 6 ] && [ "$mem_gb" -le 14 ] || { echo "WALK_MEM_GB must be 6-14" >&2; exit 2; }
free_gb=$(free -g | awk '/^Mem:/{print $7}')
[ "$free_gb" -ge "$mem_gb" ] || { echo "only ${free_gb} GB free; wait until ${mem_gb} GB is free" >&2; exit 2; }
ss -ltn | grep -q ":$port " && { echo "port $port is already in use" >&2; exit 2; }
dead=http://127.0.0.1:9
# AGENT_SANDBOX=true makes the platform's with-product-env treat this server as a sandbox: these explicit values
# win over the synced .env.local, file-sourced production values are neutralised, and a production URL stops the start.
systemd-run --user --unit="$unit" --collect -p MemoryMax=${mem_gb}G --working-directory="$repo/$app" --setenv=PATH="$PATH" \
  --setenv=AGENT_SANDBOX=true \
  --setenv=LOCUS_CLOUD_RUN_WORKER_URL=$dead --setenv=CLOUD_RUN_WORKER_URL=$dead --setenv=REACH_CLOUD_RUN_WORKER_URL=$dead \
  --setenv=REACH_WEB_CLOUD_RUN_WORKER_URL=$dead --setenv=REACH_WORKERS_NOTIFY_URL=$dead --setenv=LOCUS_KEYWORDS_WORKER_URL=$dead \
  --setenv=LOCUS_KEYWORDS_LOCUS_KEYWORDS_WORKER_URL=$dead --setenv=LOCUS_WORKERS_LOCUS_KEYWORDS_WORKER_URL=$dead \
  --setenv=NEXT_PUBLIC_CHAT_WORKER_URL=$dead --setenv=LOCUS_WORKERS_NOTIFY_URL=$dead --setenv=LOCUS_WORKERS_URL=$dead \
  --setenv=VISIBILITY_WORKER_URL=$dead --setenv=LOCUS_VISIBILITY_WORKER_URL=$dead \
  /bin/sh -c 'pnpm dev' >/dev/null
i=0
until ss -ltn | grep -q ":$port "; do
  sleep 3; i=$((i+1))
  systemctl --user is-active --quiet "$unit" || { echo "dev server exited; see: journalctl --user -u $unit -n 40" >&2; exit 1; }
  [ $i -lt 100 ] || { echo "no listener on :$port after 5 minutes" >&2; exit 1; }
done
key=$(curl -s "http://localhost:$port/sign-in" | grep -o 'pk_[a-z]*' | head -1 || true)
echo "unit $unit up on :$port, served key: ${key:-none found}"
[ "$key" = pk_test ] || { echo "RULE ZERO: served key is not pk_test; stopping" >&2; systemctl --user stop "$unit"; exit 2; }
