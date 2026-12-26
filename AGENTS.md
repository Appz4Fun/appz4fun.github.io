# AGENTS.md

This repo is the Appz4Fun org site (https://appz4fun.xbmc4lyfe.com/) and the source of **Oxide**, the design
system every Appz4Fun project uses. Its README is the org's product index.

## How it is built

- `oxide/products.json` is the single source of truth: the org entry plus every product (id, name, metal,
  light/dark accent, tagline, links, hex glyph markup, and whether it is a flagship).
- `python3 tools/build.py` generates everything else from it. Never hand-edit these generated files:
  `oxide/products.css`, `assets/cards/*`, `assets/glyphs/*`, `assets/wordmark-*.svg`, `favicon.svg`,
  `index.html`, `design-system.html`, `README.md` and `profile/README.md`.
- Hand-written files are `oxide/oxide.css` (tokens and components), `tools/build.py`, `tools/pages.py`
  and `tools/agents_section.py`.
- Python 3 standard library only, with no dependencies and no build step beyond `tools/build.py`.

## Rules

- Run `python3 tools/build.py` after any change and commit the regenerated files with it. The Cloudflare
  workflow rebuilds on push, fails if a product accent misses WCAG AA (4.5:1 on paper, surface, its soft
  tint and as button text) in either theme, and fails if the committed output is stale.
- A new product's accent must be a distinct metal hue that passes the contrast check. Its glyph must fit the
  64 px hex grid, sit inside the middle 32 px and use 4–5.5 px rounded strokes drawn with `{fg}`.
- Product accents mark identity and the primary action only. State always uses patina, steel, amber and
  ember. Don't add other colors to `oxide.css`.
- Keep `--rust` and `--rust-soft` as aliases of `--accent`: RustyGet and warmup-rs stylesheets depend on them.
- Pages must work at 390 px with no horizontal scroll, in light and dark, and with reduced motion.
- `profile/README.md` is copied by hand into the public `Appz4Fun/.github` repo (path `profile/README.md`).
  After it changes, update that copy too.

## Product repos

Each product repo's `AGENTS.md` carries a generated Oxide section between `<!-- oxide:start -->` and
`<!-- oxide:end -->`. After you change a product in `products.json`, refresh it from that repo with:

```bash
python3 /path/to/appz4fun.github.io/tools/agents_section.py <product-id> AGENTS.md
```

RustyGet and nzbget-dupe-proxy (`submit_dupes_from_nzbhydra2`) require every commit to be authored,
committed and SSH-signed as xbmc4lyfe. Follow each product repo's own commit rules.

The marker examples above are literal documentation. Never run the section updater on this
guide. To preview a product block without writing files, run `python3 tools/agents_section.py atlas`
from the site root, substituting the registry ID as needed. Confirm downstream edits are in
scope and follow the destination repository's workflow for each copy.

## Setup and validation

- Use Python 3.12 to match CI. Run commands from the repository root. The build prints contrast
  ratios for each entry and theme. Inspect both HTML pages, the CSS and SVGs, and both READMEs
  for affected products. The root README uses relative card paths and the profile uses absolute URLs.
- For generator changes, test special characters in names and taglines and a failing accent in a
  disposable copy. Expect escaped text and a nonzero exit on insufficient contrast. For section
  changes, apply twice to a scratch product guide and verify one stable block and unchanged
  surrounding instructions. For visual changes check both pages, keyboard focus and narrow
  layouts in each theme. These checks are manual. There is no separate unit test suite.
- Reproduce the `check` job in `.github/workflows/pages.yml` on a clean checkout of the candidate
  with Bash and Node.js 24. Packaging creates `dist/` and fails if it already exists. Use a fresh
  worktree for a repeat run. The last command may download Wrangler via npm and does a dry run only.

```bash
set -e
python3 tools/build.py
git diff --exit-code
test -z "$(git ls-files --others --exclude-standard)"
bash tools/package.sh
npx --yes wrangler@4.177.0 deploy --dry-run
```

Publishing is automated on main after checks pass. Verify the deployment job's HTTPS comparisons
against the packaged files. Keep credentials, private infrastructure and machine-specific details
out of files, logs and GitHub discussions. Preserve GitHub Pages settings and deployment behavior.

## Code Review Rules

Report concrete regressions with the triggering input, affected output, downstream impact and
missing check. Prioritize broken shared assets, unsafe publishing and accessibility failures.

- Flag duplicate IDs, broken public paths and obsolete cards or glyphs left after renames. The
  generator writes current assets without removing old ones and packaging copies matching SVGs.
  Check flagship sizing, both theme variants, alt text and links in each README.
- Check escaping of registry text in HTML and SVG. Review glyph markup and link targets directly.
  Flag changes that overwrite product instructions outside the managed block.
- Check `data-product` on the root and nested elements with system colors and explicit
  `data-theme` overrides. Flag broken aliases, insufficient contrast, clipped content at 390 px,
  missing focus indicators and motion that ignores reduced-motion preferences.
- Check the package allowlist, root rewrite in `dist/_redirects` and asset handling in
  `wrangler.jsonc`. Flag sources or secrets in the upload, bypassed generation or live checks,
  changes weakening the same-repository and member checks for PR author, actor and triggering
  actor on self-hosted runners, or deployment from a PR.

## Development Workflow and Definition of Done

Apply the Appz4Fun lifecycle to every repository change, including docs, dependencies, fixes,
features, refactors and performance work. Respect explicit narrower scope such as local-only,
review-only, no merge or no deployment. Within authorization own delivery end to end. Decide
routine matters independently and continue through waits, corrections and verification.

1. **Claim before implementation.** Search GitHub issues, existing work, branches and PRs.
   Coordinate with the current owner and avoid duplication. Reuse an appropriate issue or create
   one with a meaningful title, problem, expected behavior, acceptance criteria and reproduction
   steps for bugs where applicable. Comment that you are working on it. Claim only the current
   queue item and reference it throughout delivery.
2. **Start current.** Inspect `git status`, preserve all unrelated and uncommitted work, fetch
   origin and create a dedicated branch following repository naming conventions from the latest
   `origin/main`. Isolate concurrent or unrelated work in a separate worktree. Never interfere
   with another contributor's branch or push development changes directly to main.
3. **Plan and implement.** Check acceptance criteria against the implementation, tests, downstream
   dependencies and compatibility risks. For complex work plan implementation and validation first.
   Fix the root cause. Follow existing architecture and conventions with straightforward, maintainable
   production code. Avoid unrelated refactors and unnecessary dependencies. Preserve compatibility
   unless a break is explicitly authorized. Handle edge cases and failures, preserve observability,
   privacy, security and data integrity, update affected docs and examples and remove debug code.
4. **Validate locally.** Run applicable formatting, lint, static and type checks, builds, unit,
   integration, end-to-end, regression, coverage, platform and performance checks above or in the
   affected component. Add or update tests. For bugs reproduce and show the regression test failing
   before the fix where practical, then passing. Test features with normal, invalid, boundary and
   failure inputs and existing integrations. For performance compare baseline and candidate with
   equivalent hardware and inputs, measure improvement and check correctness and resource use.
   Investigate unexpected failures, distinguish pre-existing problems, fix regressions and rerun
   affected checks. Report skipped, unavailable and failed checks accurately.
5. **Self-review before committing.** Read the entire diff against acceptance criteria. Check for
   unintended behavior, unrelated files, sensitive data, generated artifacts and missing tests or
   documentation. Run `git diff --check` and correct issues. Stage only task changes.
6. **Commit and publish.** Use descriptive messages following repository conventions.
   Push the branch to GitHub and verify the expected remote commits
   and head. Never overwrite anyone else's work.
7. **Open a focused PR to main.** Use a descriptive title and link the issue. Explain the problem,
   implementation, architectural decisions, validation, compatibility and remaining risks. Include
   measurements for performance work and screenshots or demos for visual changes.
8. **Obtain independent review.** Request Codex review on the published head unless automatic or
   existing review already covers it or is running. Avoid duplicate requests. Run review and CI
   concurrently when practical. Wait for completed review and verify the exact SHA. Self-review,
   timeouts and silence never count. Only if Codex is demonstrably unavailable, malfunctioning or
   out of tokens, use an independent cleanroom reviewer in a fresh context. Give them the original
   issue and criteria. Have them read applicable instructions, inspect the full changes, surrounding
   code and tests, independently assess correctness and regressions and report actionable findings
   without the implementer's conclusions. Record the fallback reason and results in the PR.
9. **Address every human and automated comment.** Investigate each. Fix valid findings, add
   regression coverage where applicable, revalidate, commit and push, then reply directly explaining
   the fix. Verify disputed behavior and reply with supporting evidence. Resolve each thread only
   after addressing it. Acknowledge general comments even when GitHub offers no resolution control.
   After each push verify the remote head, obtain fresh independent review and repeat until the
   latest revision is reviewed, all findings addressed, all comments answered and all threads resolved.
10. **Require green CI/CD.** Monitor every applicable check to successful completion. Read actual
    failure logs, investigate flakiness instead of blind retries, fix causes, revalidate and push
    corrections through review. Resume after monitoring timeouts. Never weaken tests, skip required
    checks or bypass protections or approvals.
11. **Recheck immediately before merge.** Fetch origin, verify the branch includes latest main
    and check for conflicts. If main moved, update the branch, resolve conflicts carefully, rerun
    affected local checks and repeat publication, independent review and CI. Repeat if another PR
    lands first. Confirm the current head is the reviewed and validated SHA, all feedback is handled,
    checks are green, required approvals and protections are satisfied and the PR is mergeable.
12. **Squash through GitHub.** Use server-side Squash and merge into main via GitHub UI, API or CLI
    with a meaningful title and description. Never squash locally, push a local merge to main or
    use administrative overrides. Confirm GitHub reports the PR merged.
13. **Verify delivery.** Record the squash SHA, fetch remote main and verify the commit, GitHub
    signature and expected content there. Monitor applicable post-merge workflows through success.
    Investigate and address failures through this workflow. Do not initiate extra deployments
    outside scope or claim deployment without verifying it.
14. **Close the issue.** Even after automatic closure, comment on the original issue with the
    change, cause where relevant, how it works, validation results, behavior or performance impact,
    PR link, squash SHA and follow-ups. Close it after verification and confirm closed status.

### Definition of Done

Check every applicable item before declaring delivery complete.

- [ ] Issue identified and claimed by comment. Dedicated branch started from current main.
- [ ] Implementation and acceptance criteria complete. Tests and docs updated as needed.
- [ ] Local validation passed and entire diff self-reviewed. Commits pushed and PR linked.
- [ ] Latest head independently reviewed. Findings addressed, comments answered and threads resolved.
- [ ] Latest main included, CI/CD green, protections and required approvals satisfied.
- [ ] GitHub squash merged, SHA and changes verified on remote main and post-merge checks passed.
- [ ] Completion posted and issue confirmed closed.
- [ ] Final report delivered with issue and PR URLs, changes, tests and results, independent review
      outcome, findings and resolutions, CI/CD status, squash SHA, merge verification, issue status
      and remaining limitations or follow-ups.

If genuinely blocked, report completed work, the blocker, attempts, remaining work and required
intervention. Keep ownership through routine waits and never report incomplete work as done.
