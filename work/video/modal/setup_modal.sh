#!/bin/bash
# Sets up Modal (cloud render machines) in a fresh session: the client and proxy support. The token is NOT kept in this
# repository (it is public): it comes from the environment (MODAL_TOKEN_ID, MODAL_TOKEN_SECRET), set by the owner.
# A token once saved here (Dec 12) leaked and was used by someone else for GPU work (Dec 19): never put one in the repo.
# Run once per session: bash work/video/modal/setup_modal.sh
set -e
: "${MODAL_TOKEN_ID:?set MODAL_TOKEN_ID in the environment (never in the repo)}"
: "${MODAL_TOKEN_SECRET:?set MODAL_TOKEN_SECRET in the environment (never in the repo)}"
pip install -q 'modal[api-proxy-support]'
modal token set --token-id "$MODAL_TOKEN_ID" --token-secret "$MODAL_TOKEN_SECRET" --profile=owner
modal profile activate owner
modal app list >/dev/null && echo "Modal ready"
