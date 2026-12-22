# AGENTS.md: the rulebook for any AI helper in `.github`

Read by Claude Code (through `CLAUDE.md`), Codex, Cursor, Copilot, Gemini CLI and any helper that honours this file.
People are welcome too. This repository holds the organisation's profile, the welcome letter (`OPENING-YOUR-GIFT.md`) and its decks, and the defaults every repository here shares.

## This home's own rules for words (Entheo Community)

EntheoCommunity is Entheo Community's corner of GitHub, set up by a member and looked after by Christopher W
(`drasticstatic` on GitHub). Every helper here keeps to these, above anything else on this page:

1. **The community's own site is its front door:** <https://www.entheo.community/>. Point to it; never copy its pages.
2. **Only the community's own published words,** quoted exactly, with the page they come from. Nothing in the
   community's voice, nothing rounded up, nothing inferred. Name people only as the community's own pages name them.
3. **Nothing about any sacrament, practice or belief beyond the community's own public words, and no claim of any kind
   about health, law, safety, sourcing or outcomes.** For those, link to the community's own pages, never summarise them.
4. **Nothing private:** nothing from the community's own documents, gatherings, calls or messages; no email address,
   phone number or handle in any file.
5. **The mark** in `brand-assets/logo/` is the community's, used as it is: never redrawn, recoloured or cropped.
6. **The community decides what stays.** One word from it changes any page, takes the home over, or takes it down.
   `ready` and `indexable` on the front page change only on its word.

## How the work is done

- Sync first: `git pull --rebase --autostash`. Never `git push --force`.
- Work on a branch and open a pull request against `main`. A person with the role merges it, with a merge commit.
- No secrets, ever: never read, print or commit `.env` files, keys or tokens; never use `--no-verify`.
- No `rm`, no `git rm`: move with `git mv`, mark retired.
- Every commit carries the fleet's two trailer lines
  ([`my-template/AGENT-SYNC/README.md`](https://github.com/drasticstatic/my-template/blob/main/AGENT-SYNC/README.md)).
- The procedures for this home: `ops-standard-operating-procedures` (`START-HERE.md`, then SOP-OPS-002 and SOP-IT-004).
