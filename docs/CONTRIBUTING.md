# Contributing

Hyprvolt is no longer developed and its repository is archived, so it takes no
issues or pull requests. [Punchdown](https://github.com/hyprlab/punchdown), its
successor, does. What follows is how Hyprvolt was worked on, for anyone who
forks it.

The conventions anyone editing this repository follows, human or AI. Bug
reports, ideas and pull requests are all welcome, and a clear bug report is
often as useful as a patch.

## Setting up

```sh
python3 -m venv .venv && .venv/bin/pip install -r requirements-dev.txt
git config core.hooksPath tools/git-hooks     # once per clone or worktree
.venv/bin/python -m pytest
.venv/bin/python run.py                       # http://localhost:8000
```

The hooks enforce the commit rules below and run the documentation check.
Without `core.hooksPath` they silently do nothing, so set it in every clone
and every worktree.

To try a change the way it will run in production, rebuild the container:
`tools/redeploy.sh`.

## Commits

**The history is the maintainer's.** Commits carry no AI tool attribution: no
`Co-Authored-By:` line for an AI assistant, no "Generated with"
footer, no session line, in a commit, a tag message, a pull request body or a
release body. The [AI notice](../README.md#ai-notice) declares how the project
is built, once, for the whole repository. One stray trailer puts the tool on
GitHub's Contributors panel, and removing it again means rewriting history.

A `Co-Authored-By:` trailer is still how a **person** is credited, with the
GitHub noreply address that resolves to their profile (see
[Credit](#credit)).

Subjects follow [Conventional Commits](https://www.conventionalcommits.org):
`type(area): summary`, lower case after the colon, imperative, no full stop,
72 characters at most and ideally nearer 50.

- Types: `feat`, `fix`, `perf`, `refactor`, `docs`, `build`, `ci`, `test`,
  `style`, `chore`, `revert`. A `!` after the type (`feat(api)!:`) marks a
  breaking change. The type is not decoration: `tools/next-version.sh` reads
  it to decide the next version ([RELEASING.md](RELEASING.md)).
- The area is where the change lives: `auth`, `setup`, `admin`, `settings`,
  `sidebar`, `sheet`, `search`, `worker`, `db`, `ui`, `docker`, `release`,
  plus the app's own: `core`, `api`, `cli`, and each module's id
  (`locations`, `documents`). Leave it out only when there is no single place.
- An issue number goes at the end: `fix(auth): keep the next page after sign-in (#12)`.
- Releases: `chore(release): 1.4.0`, `chore(release): 1.5.0-beta.1`.

The body is optional and short: why the change exists, never what the diff
already says. Past 100 words the detail belongs in `docs/` or `CHANGELOG.md`,
or the commit wants splitting. **Each body paragraph is one line, not
wrapped:** GitHub keeps every line break in a body, so text wrapped at 72
breaks a second time on a phone. Write it with `git commit -F -` and a heredoc.

No em dashes in commit messages: a colon, a comma or a full stop replaces
them.

`tools/git-hooks/commit-msg` refuses the attribution lines, em dashes, a
subject without a type, and an overlong subject or body. `pre-push` refuses to
publish any commit or tag carrying attribution. Patterns of a clone's own, one
regular expression per line, go in `.git/info/attribution`; both hooks read
them, and the file is never committed.

## Local files

Files a maintainer keeps for their own tools stay out of the repository:
list them in `.git/info/exclude`, not `.gitignore`, and never `git add -f`
them. The `pre-commit` hook refuses to commit anything listed there by name.
A new worktree does not get them: copy or link what it needs.

## Prose style

Documentation, the changelog, release notes, UI text and issue replies:

- Factual, plain language. Say what the app does, not what it enables you to
  do. No marketing, no superlatives, no "finally", no emoji.
- American spelling in anything the app shows: color, behavior, canceled.
- Changelog lines describe the change from the user's side. How it was built
  belongs in the commit.
- Comments in code explain *why*, not *what*.

## Documentation

The README is the front door and has a 200-line ceiling. Before writing a word
of documentation, decide where it goes: the table in
[docs/README.md](README.md) says. After touching any `.md`, run:

```sh
python3 tools/check-docs.py
```

It checks every relative link and anchor, that every `docs/*.md` is indexed,
that `docs/` holds Markdown only, the README's length, and the changelog's
shape and version.

Every release, patches included, gets a `CHANGELOG.md` section. The About section
renders the changelog, so a skipped section is a gap users see.

## Code

- Match what is there: the app factory, blueprints, the `{"error": "..."}`
  shape for JSON failures, `api()` in `app.js` for every mutating call.
- Schema changes go in `_migrate()` (the core's) or a module's `migrations`
  as guarded steps; a new table needs none. Never edit an old step. A step an
  older version can't read back is a MAJOR release. The rule is in
  [ARCHITECTURE.md](ARCHITECTURE.md#schema-changes).
- Every route carries `@role(...)`, and every change to a record goes through
  `core/records.py`. A new kind of record is a module ([MODULES.md](MODULES.md)).
- Anything the user typed is rendered with Jinja's escaping or `textContent`,
  never `|safe` or `innerHTML`. Foreign HTML goes through
  `sanitize.sanitize_html()` first.
- User-facing failures say what happened and what to do, in a sentence.
- Tests before committing (`pytest`), and rebuild and run the app
  (`tools/redeploy.sh`) before saying something works.

## Credit

Outside pull requests land as commits on `main` made by the maintainer,
crediting the author with a trailer that uses their GitHub noreply address:

```
Co-Authored-By: Jane Doe <12345678+janedoe@users.noreply.github.com>
```

Get the id with `gh api users/<login> --jq .id`. An address taken from their
own commit may not be linked to their account, and then they never appear as a
contributor; that can't be fixed after a tagged release without rewriting
history.

Add them to `data/CONTRIBUTORS` (their name and `@login`) and describe the
work in [CREDITS.md](CREDITS.md). How the pull request is closed is under
[Issue replies](#issue-replies).

In release notes an `@` is for people whose code, art or translation is in the
release. Reporters and requesters are named without the `@`: an @ notifies
someone and reads as authorship. `tools/release-notes.sh` strips the @ from any
handle not in `data/CONTRIBUTORS`.

## Issue replies

This covers comments on issues and on pull requests, the one that closes a
pull request included. People and agents follow different rules.

### People

Write in your own words: what changed, a screenshot, which build it will be
in. There is no set line, and `*Bot reply:*` is not for you: it only marks a
comment an agent wrote.

### Agents

Every comment an agent posts, on an issue or a pull request, starts with
`*Bot reply:*` in italics on its own line and a blank line, so it never reads
as the maintainer's own words. An agent only announces that a build carrying
the change is out, once that build is published, with exactly one of these
lines:

- An issue, at a beta: `X.Y.0-beta.K has been released with this feature.` (or
  `with this fix.`). The issue stays open.
- An issue, at a stable: `X.Y.Z stable has been released with this feature.`
  (or `with this fix.`), then close the issue.
- A pull request: `This PR has shipped in <version>`. Only a translation's
  reply says more: the release it is in, what was changed and which strings
  are still untranslated.

```
*Bot reply:*

1.4.0 stable has been released with this fix.
```

Nothing else: no description of the change, no update command, no code block,
no thanks, no em dash. An agent writes any other reply only when the
maintainer asks for it, and then keeps it brief, with anything the user has to
do as a numbered list.
