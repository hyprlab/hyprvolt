#!/usr/bin/env bash
# Prepare a release commit and tag, locally. Pushes nothing.
#
#   tools/prepare-release.sh beta [VERSION]     # on main: merges main into beta
#   tools/prepare-release.sh stable [VERSION]   # on main, or on stable-X.Y for a patch
#
# VERSION defaults to what tools/next-version.sh says SemVer calls for. If one
# is given and it disagrees, the script stops and says why: the version is the
# maintainer's call, but a mismatch has to be a decision, not an accident.
# Set FORCE_VERSION=1 to go ahead with a version that disagrees.
#
# Afterwards: review, then the publish steps in docs/RELEASING.md.
set -euo pipefail
cd "$(dirname "$0")/.."

CHANNEL="${1:?usage: tools/prepare-release.sh beta|stable [VERSION]}"
WANT="${2:-}"
INIT=$(ls */__init__.py | grep -vE '^(tests|tools)/' | head -1)

[ -z "$(git status --porcelain --untracked-files=no)" ] || { echo "The working tree has uncommitted changes." >&2; exit 1; }
[ "$(git config core.hooksPath)" = "tools/git-hooks" ] || { echo "Run: git config core.hooksPath tools/git-hooks" >&2; exit 1; }

# What SemVer calls for. When no commit calls for a release, a version named
# with FORCE_VERSION=1 still goes through: the maintainer's call, made on purpose.
suggest() {
    tools/next-version.sh "$@" && return
    local code=$?
    [ -n "$WANT" ] && [ "${FORCE_VERSION:-0}" = 1 ] && return 0
    exit $code
}

branch=$(git symbolic-ref --short HEAD)
case "$CHANNEL" in
    beta)   [ "$branch" = main ] || { echo "Prepare a beta from main (you are on $branch)." >&2; exit 1; }
            SUGGESTED=$(suggest beta)
            FORM='^[0-9]+\.[0-9]+\.[0-9]+-beta\.[1-9][0-9]*$'; SHAPE="X.Y.Z-beta.K" ;;
    stable) [[ "$branch" = main || "$branch" == stable-* ]] || { echo "A stable ships from main or stable-X.Y." >&2; exit 1; }
            SUGGESTED=$(suggest stable)
            FORM='^[0-9]+\.[0-9]+\.[0-9]+$'; SHAPE="X.Y.Z" ;;
    *) echo "usage: tools/prepare-release.sh beta|stable [VERSION]" >&2; exit 1 ;;
esac

VERSION="${WANT:-$SUGGESTED}"
[[ "$VERSION" =~ $FORM ]] || { echo "A $CHANNEL is $SHAPE; $VERSION is not one." >&2; exit 1; }
if [ "$VERSION" != "$SUGGESTED" ] && [ "${FORCE_VERSION:-0}" != 1 ]; then
    echo "SemVer calls for $SUGGESTED, not $VERSION. The commits that decide it:" >&2
    tools/next-version.sh "$CHANNEL" --why >/dev/null || true
    echo "Rerun with FORCE_VERSION=1 if $VERSION is deliberate." >&2
    exit 1
fi
if git rev-parse -q --verify "refs/tags/v$VERSION" >/dev/null; then
    echo "v$VERSION already exists." >&2
    exit 1
fi

if [ "$CHANNEL" = stable ]; then
    # A stable promotes what its betas carried; anything newer is a decision.
    beta=$(git tag -l "v$VERSION-beta.*" --sort=-v:refname | head -1)
    if [ -n "$beta" ]; then
        untried=$(git rev-list --count --no-merges "$beta..HEAD")
        [ "$untried" = 0 ] || echo "Note: $untried commit(s) on $branch were in no beta; $beta is the last one."
    fi
fi

echo "==> docs"
python3 tools/check-docs.py

if [ "$CHANNEL" = beta ]; then
    # main stays on "## Unreleased" and the last stable version; the beta
    # branch is main plus one release commit. The version line and the
    # changelog conflict on every merge, so neither is trusted to it: the
    # changelog is rebuilt from main's copy, with main's Unreleased entries
    # moved under the beta's heading. Earlier beta sections disappear,
    # superseded by this one, which carries everything the coming stable will.
    if git rev-parse -q --verify refs/heads/beta >/dev/null; then
        git checkout -q beta
        git merge -q --no-edit -X theirs main
    else
        git checkout -q -b beta
    fi
    git show main:CHANGELOG.md > CHANGELOG.md
    python3 - "$VERSION" "$(date +%F)" <<'PY'
import re, sys, pathlib
version, today = sys.argv[1:]
p = pathlib.Path("CHANGELOG.md")
t = p.read_text(encoding="utf-8")
m = re.search(r"^## Unreleased[ \t]*\n(.*?)(?=^## |\Z)", t, re.M | re.S)
if not m or not m.group(1).strip():
    sys.exit("main's Unreleased section is empty: nothing to preview.")
section = f"## Unreleased\n\n## [{version}] — {today}\n\n{m.group(1).strip()}\n\n"
p.write_text(t[:m.start()] + section + t[m.end():], encoding="utf-8")
PY
    sed -i "s/^__version__ = \".*\"/__version__ = \"$VERSION\"/" "$INIT"
    python3 tools/check-docs.py
else
    tools/bump-version.sh "$VERSION"
fi

# The tests run on the release as it will be tagged: its changelog section
# is rendered in the About window, which main's Unreleased one never is.
echo "==> tests, on the release as it will ship"
if [ -x .venv/bin/python ]; then py=.venv/bin/python; else py=python3; fi
if ! "$py" -m pytest -q; then
    echo "Tests failed on v$VERSION as it would ship; nothing is committed." >&2
    echo "Back out with: git checkout -- . && git checkout $branch" >&2
    exit 1
fi

git add CHANGELOG.md "$INIT"
git commit -q -m "chore(release): $VERSION"
git tag -a "v$VERSION" -m "$VERSION"
echo
echo "==> v$VERSION committed and tagged on $(git symbolic-ref --short HEAD). Nothing is pushed."
echo "    Review: git show --stat HEAD && tools/release-notes.sh $VERSION"
echo "    Then follow docs/RELEASING.md from \"Ship it to $CHANNEL\"."
