#!/bin/sh
set -eu

[ "${WORKFLOW_TESTFLIGHT_NOTES:-}" = 1 ] || exit 0
[ -n "${CI_PULL_REQUEST_NUMBER:-}" ] || exit 0
[ -d "${CI_APP_STORE_SIGNED_APP_PATH:-}" ] || exit 0

notes_directory=$(dirname "${CI_PROJECT_FILE_PATH:?Missing Xcode Cloud project path}")/TestFlight
notes_file="$notes_directory/WhatToTest.en-US.txt"
pr_reference=${CI_PULL_REQUEST_HTML_URL:-PR #${CI_PULL_REQUEST_NUMBER}}

# Read the PR tip, since the archive checkout can be a synthetic merge.
tester_notes=
if [ -n "${CI_PULL_REQUEST_SOURCE_COMMIT:-}" ] && [ -n "${CI_PRIMARY_REPOSITORY_PATH:-}" ]; then
    if ! tester_notes=$(git -C "$CI_PRIMARY_REPOSITORY_PATH" show -s \
        --format='%(trailers:key=TestFlight-Notes,valueonly,unfold)' \
        "$CI_PULL_REQUEST_SOURCE_COMMIT" -- 2>/dev/null); then
        tester_notes=
        printf '%s\n' 'Could not read the PR tip. Using the PR reference for TestFlight notes.' >&2
    fi
fi

mkdir -p "$notes_directory"
{
    if [ -n "$tester_notes" ]; then
        printf '%s\n\n' "$tester_notes"
    fi
    printf 'Pull request: %s\n' "$pr_reference"
} > "$notes_file"
printf '%s\n' 'Wrote TestFlight/WhatToTest.en-US.txt.'
