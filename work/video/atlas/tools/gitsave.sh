#!/bin/bash
# commit what is named and push:  gitsave.sh "message" PATH...
cd /home/user/shetachim; m="$1"; shift; git add "$@"; git commit -q -m "$m

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TCiTaECoXvYgttnoE9QoUQ"
git remote set-url origin https://github.com/yechezkelbinstok-dev/shluchim
flock /tmp/claude-0/s/744041121381/scratchpad/git.lock timeout 45 git push -q origin HEAD:ccr-af8db310-68mmhz && git log --oneline -1
