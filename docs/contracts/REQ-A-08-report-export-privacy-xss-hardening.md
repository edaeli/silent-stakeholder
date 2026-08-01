# REQ-A-08 — harden the HTML report export for privacy and XSS

**Owner:** integration lead for `report.py` and `tests/test_report.py`; Block D
for run-manifest/artifact production; Block E for distribution wording and the
corpus-license boundary

**Severity:** P0 before exporting or hosting a real-run report

**Scope:** the standalone HTML exporter and its tests. The existing Streamlit/UI
work is explicitly out of scope.

**Partial update at `3bf057c`:** title escaping, GitHub URL filtering, a
deny-by-default CSP, public-by-default span redaction, and five focused tests
landed independently. Keep this request open for strict artifact/manifest hash
binding, stale optional-artifact refusal, duplicate/size/symlink checks, atomic
replacement, internal-export acknowledgement/safe destination, browser canary
coverage, and a script-hash CSP rather than `unsafe-inline`.

## Current exploitable and privacy-sensitive paths

The exporter correctly keeps artifact strings out of `innerHTML`, escapes `<`
inside its JSON data block, and uses `textContent`. Those controls must stay.
Three remaining paths still make a real-run export unsafe to distribute:

1. `render()` substitutes the CLI `--title` directly into `<title>` with
   `TEMPLATE.replace`. A title such as `</title><script>...</script>` becomes
   executable markup.
2. A roadmap URL from an artifact is assigned directly to `a.href`. A
   `javascript:`, `data:`, `file:`, credential-bearing, or unexpected-host URL
   can become an active navigation when the reader clicks it.
3. The default payload includes verified review spans. The unresolved corpus
   licence forbids publishing real review text; a convenient single HTML file
   is especially easy to attach, host, or commit accidentally.

There is also an integrity failure mode: malformed/missing artifacts currently
degrade to empty defaults, and an undeclared stale `stability.json` is read when
present. A polished report can therefore look valid while mixing incomplete or
old files. Security of the export includes refusing that provenance ambiguity.

## Required implementation

### 1. Make markup construction non-injectable

- Never substitute user/artifact data into the template as markup. Put the
  dynamic title in the typed payload and set both the visible title and
  `document.title` through a text-safe operation, or HTML-escape it with the
  standard library before insertion.
- Preserve the `<` escape for serialized JSON and test all tag-closing and
  Unicode separator cases. Do not introduce `innerHTML`, `outerHTML`,
  `insertAdjacentHTML`, `document.write`, string-built event handlers, `eval`,
  or `Function`.
- Validate links before creating an anchor. Only HTTPS links to the repository
  host declared by the verified run scope are active; require no username,
  password, non-default port, control characters, or encoded scheme tricks.
  Anything else renders as inert text with a machine-readable warning.
- Add a restrictive CSP to the self-contained document: deny by default, deny
  objects/base/forms/frames/connections/images, allow only the inline style and
  exact fixed script needed by the report (prefer a script hash over
  `unsafe-inline`). Keep `rel="noopener noreferrer"` for the allowed new tab.

### 2. Default to a public-safe projection

Introduce explicit export profiles and make `public` the default:

- `public`: synthetic demo spans may be shown, but a real run contains no
  `Signal.text`, quote/span text, reviewer notes/identity, label return, raw
  artifact blob, environment value, token, credential, or local filesystem
  path. Evidence is represented by stable signal IDs, counts, verification
  status, and public roadmap metadata only.
- `private-evidence`: short verified review spans may be included only with an
  explicit acknowledgement flag. Mark every page `PRIVATE — LICENSE
  RESTRICTED`, require an outside-repository or gitignored destination, and use
  owner-only file permissions where the platform supports them.

The payload must be built from a field allowlist; do not serialize an entire
manifest or source record and then try to redact it. The command prints the
profile and whether restricted text was included, without printing that text.

### 3. Bind the report to one complete run

Before rendering, require the manifest to declare the artifacts the report
uses and verify their hashes, schema versions, run identity, and shared scope.
Read `stability.json` and calibration material only when the manifest declares
their hashes and the hash matches. Missing, malformed, duplicate-key, oversized,
symlinked-outside-root, mixed-run, or hash-mismatched input is an error.

Write to a same-directory temporary file, flush it, and atomically replace the
destination only after all validation and rendering succeed. Refuse a symlink
destination and refuse writing a private export inside a tracked path. On any
failure, return nonzero and leave an existing good output byte-identical; never
leave a partial HTML file.

## Required acceptance tests

The integration lead adds these to `tests/test_report.py` (and a browser-level
offline security test where needed):

1. A hostile title containing `</title>`, script/image/style tags, entities,
   quotes, NUL/control characters, and U+2028/U+2029 round-trips only as text;
   no new DOM node or handler appears.
2. Hostile values in every rendered artifact field remain text. Playwright opens
   the file, records zero dialogs and zero external requests, and confirms the
   canary never executes.
3. `javascript:`, mixed-case/whitespace-obfuscated schemes, `data:`, `file:`,
   protocol-relative, credential-bearing, wrong-host, and wrong-port roadmap
   URLs never become clickable. One canonical expected HTTPS issue URL does.
4. The effective CSP blocks inline injection, objects, frames, forms, remote
   fetches, and image beacons while the legitimate report script still runs.
5. A real-run `public` export does not contain a unique sentinel placed in a
   signal/verified span, reviewer metadata, a fake token, or an absolute local
   path. It still contains IDs/counts needed for traceability.
6. A real-run private export without both explicit acknowledgement and a safe
   destination is rejected. A permitted private export carries the warning and
   never becomes tracked by Git.
7. Missing/malformed/duplicate-key/oversized input, manifest or artifact hash
   drift, a stale undeclared stability/calibration file, an input symlink that
   escapes the run root, and an output symlink all fail before replacement.
8. Generation is deterministic for the same validated payload (apart from any
   documented security nonce), performs no network access, and never logs
   restricted content.

## Fail-closed release rule

Until these tests pass, only the synthetic `examples/demo` report may be shared.
A real report must not be committed, hosted, emailed, or used as a public demo.
If the exporter cannot prove the profile, provenance, hashes, and destination,
it emits no new report. An empty-looking fallback page is not an acceptable
recovery for invalid production artifacts.
