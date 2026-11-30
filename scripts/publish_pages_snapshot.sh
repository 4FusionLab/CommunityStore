#!/usr/bin/env bash
# Publish one CI-built directory as a Git tree without modifying the checkout.
set -euo pipefail
component=$1
directory=$(cd "$2" && pwd)
ref="refs/heads/pages-$component"
git_dir=$(git rev-parse --absolute-git-dir)
git config user.name 'github-actions[bot]'
git config user.email '41898282+github-actions[bot]@users.noreply.github.com'

parents=()
if [[ -n "$(git ls-remote origin "$ref")" ]]; then
    git fetch --depth=1 origin "$ref"
    previous=$(git rev-parse FETCH_HEAD)
    previous_run=$(git show -s --format='%(trailers:key=Run-Number,valueonly)' "$previous")
    if [[ "$previous_run" =~ ^[0-9]+$ ]] && (( previous_run > GITHUB_RUN_NUMBER )); then
        echo "Keeping the snapshot published by the newer run $previous_run."
        exit 0
    fi
    parents=(-p "$previous")
fi

# A fresh index excludes every file outside this component, including deleted files.
export GIT_INDEX_FILE="$RUNNER_TEMP/$component.git-index"
git -C "$directory" --git-dir="$git_dir" --work-tree="$directory" add --force --all .
tree=$(git write-tree)
commit=$(git commit-tree "$tree" "${parents[@]}" -m "chore($component): publish CI snapshot" \
    -m "Run-Number: $GITHUB_RUN_NUMBER" -m "Source: $GITHUB_SHA")
git push origin "$commit:$ref"
