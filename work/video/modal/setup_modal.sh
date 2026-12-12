#!/bin/bash
# Sets up Modal (cloud render machines) in a fresh session: the client, proxy support, and the owner's token.
# Run once per session: bash work/video/modal/setup_modal.sh
set -e
pip install -q 'modal[api-proxy-support]'
modal token set --token-id ak-VVxU0GX95efRllpmCpmVXT --token-secret as-moPEACD82qqaLy30QtjHyo --profile=yechezkelbinstok-dev
modal profile activate yechezkelbinstok-dev
modal app list >/dev/null && echo "Modal ready"
