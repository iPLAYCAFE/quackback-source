# Release `0.18.0-ipc.unified51-20261219` (draft)

- **Status:** draft only. No image has been built from it and no portal runs it. All six portals run `0.18.0-ipc.unified50-20261219`. Cutting an image or rolling any portal needs its own operator GO. `servedImageDigest` and `servedAt` stay `null`.
- **Why it exists:** it carries the fork side of the `QuackbackIO/quackback#1908` follow-up push (`00b8e6883`, `2026-12-19`). `unified50` is published and is left unchanged, so `releases/0.18.0-ipc.unified50-20261219/` still describes the image the portals run.
- **Upstream:** same base as `unified50`: `QuackbackIO/quackback` `main` at `8ffbea1ea9c7d9ec5b298dac6cf1a5570229c84f`. `bun.lock`, `schemaDigest` (`2462ab10...`, `ledgerLength: 352`), `post-apply.py` and `locales-overlay.json` are unchanged.
- **Patch count:** `21` ordered patches. 20 are byte-identical to `unified50`; only `31-portal-header-nav-responsive-wrap.patch` changes.

## `31-portal-header-nav-responsive-wrap.patch`

- Now byte-identical to `#1908`'s diff for `portal-header.tsx` and `portal-header-renders.test.tsx` at head `00b8e6883` (no other fork patch touches either file, and both files are identical on `8ffbea1ea` and on `#1908`'s base `d09376140`).
- Change from `unified50`: each nav item drops `shrink-0 whitespace-nowrap`, and the nav drops `md:whitespace-normal`. The nav keeps `whitespace-nowrap`, which its items inherit, and an item whose label cannot wrap never shrinks below it, so the layout is the same. The nav JSX is also split over lines as Prettier (`printWidth: 100`) formats it.
- Reason: upstream's `perf` job measured `/hc` at 29.49 KB of HTML (`doc:help-center`, `sweep:doc:anon:/hc`) against a 28 KB ceiling, or 29.4 KB with its 5% tolerance. After the trim `/hc` measures 29.34 KB and passes on that tolerance; upstream `main` itself measures 29.29 KB. `#1908` CI at `00b8e6883`: 25 pass, 8 skipped, including `perf`.
- Checked on `fb-dev` `/hc` (7 nav items) by applying the same class change to the live DOM at 375, 820, 1100, 1280 and 1366 px. Below `md` the nav scrolls on one line; from `md` to `xl` it sits on its own row; at `xl` and above it shares the row with the logo. No label wraps at any width.
