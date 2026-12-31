# AGENTS.md

For Claude Code, Google Antigravity and other agents. Read [`README.md`](README.md) first: this repository is the public source offer of our Quackback portals (AGPL-3.0, section 13).

- **This repository is public.** No secrets, no customer data, no internal addresses, and nothing about a security weakness that is not published yet.
- **Never change or remove a published release.** A new one is a new folder: "Adding a release" in the README.
- A merge here changes nothing live. The image is built and rolled out from `iPLAYCAFE/platform` (private): `docs/STATE.md` §3 there says what the portals run, `docs/OPERATIONS.md` how they are rolled.
- Work on a branch, open a pull request, never push to `main`. The operator reads Thai.
- Check: `sh apply.sh <release> <new directory>` ends with `source ready`.
- When the portals serve a new release, correct "Served at" in the README in the same week.
