#!/bin/sh
# Lint every post not listed in lint-exempt.txt. A finding fails the build.
status=0
for post in _posts/*; do
  grep -qxF "$post" tools/lint-exempt.txt && continue
  python3 tools/ricklint.py --essay "$post" || status=1
done
exit $status
