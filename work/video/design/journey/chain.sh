#!/bin/bash
# run the name pipeline over pieces in order, pushing each piece's plan to GitHub as soon as it is done
# (kept in the repo; logs in $S/pc_CLIP.log)
S=/tmp/claude-0/s/744041121381/scratchpad; J=/home/user/shetachim/work/video/design/journey
for c in "$@"; do
  # (a piece whose build fails is reported and not saved as done)
  if ! bash $J/planclip2.sh $c > $S/pc_$c.log 2>&1; then echo "FAILED: $c (see $S/pc_$c.log)"; continue; fi
  cp $S/pc_$c.log $J/journeys/names/log_$c.txt
  ( flock 9; cd /home/user/shetachim && git add work/video/design/journey/journeys/names && \
    git commit -q -m "Name plan and checks: $c

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TCiTaECoXvYgttnoE9QoUQ" && timeout 600 git push -q https://github.com/yechezkelbinstok-dev/shluchim HEAD:ccr-af8db310-68mmhz ) 9>/tmp/claude-0/s/744041121381/scratchpad/git.lock
done
