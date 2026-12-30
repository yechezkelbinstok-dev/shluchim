#!/bin/sh
# Vercel's "ignored build step" (vercel.json): exit 0 skips publishing, exit 1 publishes. Only the live branch is
# published, and only when something scripts/vercel-site.sh copies has changed since the last publish (a push of only
# research files or of the video project's sources doesn't use up one of the free plan's 100 a day). Where it can't
# tell (the first publish, or the last one's commit not in Vercel's copy), it publishes.
[ "$VERCEL_GIT_COMMIT_REF" = "claude/bold-albattani-aqfnj9" ] || exit 0
[ -n "$VERCEL_GIT_PREVIOUS_SHA" ] || exit 1
git cat-file -e "$VERCEL_GIT_PREVIOUS_SHA^{commit}" 2>/dev/null || exit 1
git diff --quiet "$VERCEL_GIT_PREVIOUS_SHA" HEAD -- index.html web video davening chazan \
  data/shetach-history.json data/head-photos.json data/world-shetach-history.json work/card-preview work/video && exit 0
exit 1
