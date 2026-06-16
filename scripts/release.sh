#!/usr/bin/env bash

set -euo pipefail

if [[ $# -ne 1 ]]; then
    echo "Usage:"
    echo "./scripts/release.sh <version>"
    exit 1
fi

VERSION="$1"

echo "Preparing QuantMind release ${VERSION}"

git diff --quiet || {
    echo "Working tree is not clean."
    exit 1
}

echo "Running validation..."

./scripts/lint.sh

./scripts/test.sh

echo "Creating git tag..."

git tag -a "${VERSION}" \
    -m "QuantMind ${VERSION}"

echo "Release tag created:"
echo "${VERSION}"

echo
echo "Push release with:"
echo "git push origin main --tags"
