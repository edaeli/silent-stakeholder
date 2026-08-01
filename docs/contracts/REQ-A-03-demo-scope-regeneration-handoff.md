# REQ-A-03 — demo scope and regeneration handoff

- **From:** block-a
- **Implementation owner:** block-d
- **Integration/release verification:** block-a or the integration lead
- **Scope:** non-UI demo manifest generation, tests, and synthetic fixture regeneration only

`app.py` and the roadmap-quote rendering blocker are explicitly out of scope. Do not edit UI,
real-run artifacts, review packets, status files, or data.

## Required demo scope

Every manifest stamped with `mode: "demo_fixture"` must merge, not replace, this exact payload into
its existing `scope` object:

```python
{
    "product": "ExamplePress for Android (synthetic)",
    "signal_window": "synthetic fixture",
    "roadmap_snapshot": "synthetic fixture",
}
```

Keep the existing `analysis_mode`, `analysis_as_of`, `evidence_window`, public-planning-proxy, and
absence-claim fields emitted by `src.run._artifact_scope`. The three values above are the explicit,
human-readable demo scope required by the release gate; they must never contain a real product,
review window, or repository snapshot.

## Single source of truth

Block-d should define the payload once in `src/run.py` and expose one small non-mutating helper,
for example `_as_demo_manifest(manifest: Mapping[str, Any]) -> dict[str, Any]`, which:

1. copies the supplied manifest;
2. sets `mode` to `demo_fixture`;
3. copies the existing `scope`, updates it with the exact payload above, and reattaches it; and
4. returns the new mapping without changing its input.

Use that helper from both `src.run._stamp_demo_mode` and `examples.regenerate_demo.main`. Remove the
independent product-only manifest patch in `examples/regenerate_demo.py`; two separately typed
scope payloads are the drift that this contract is intended to prevent. Keep the current artifact
wrappers, pinned demo timestamps, hashing backend, `Gap.model_validate` checks, and evidence-ID
validation unchanged.

## Tests

Add or extend coverage in `tests/test_run.py` to require:

- the helper preserves existing scope fields, adds the exact three demo values, and does not mutate
  its input;
- `python -m src.run demo --out-dir <temp>` emits those fields in `run_manifest.json` and retains
  `mode: "demo_fixture"` on every wrapped artifact;
- a monkeypatched `_git_commit` value survives unchanged as manifest `code_version`;
- config and combined inference-contract hashes still match checked-out files; and
- two independent temporary demo runs have identical canonical `top_gaps.json` and identical rank
  tuples.

Do not make tests run the in-place fixture generator against the repository. Test generation in
temporary directories; reserve the sanctioned in-place command below for the owned regeneration
step.

## Two-commit regeneration and provenance rule

Use two commits:

1. **X — generator commit:** commit the `src/run.py`, `examples/regenerate_demo.py`, and
   `tests/test_run.py` implementation while the worktree is otherwise clean.
2. From clean commit X, force offline mode and regenerate the synthetic fixture:

   ```powershell
   $env:FIRECODE_OFFLINE="true"
   $env:PYTHONDONTWRITEBYTECODE="1"
   .venv\Scripts\python.exe -m examples.regenerate_demo
   ```

3. **Y — fixture commit:** after validation, commit only the regenerated `examples/demo/**` files.

The regenerated manifest's `code_version` must equal X, the commit whose code produced it. Require
`git merge-base --is-ancestor X Y` to succeed and require no changes to `config/pipeline.json` or
the declared inference-contract files between X and Y.

Do **not** require `code_version == Y`. A commit hash is derived from its tree, and the tree includes
`run_manifest.json`; writing Y into that manifest changes the tree and therefore changes Y again.
Exact equality with the containing fixture commit is self-referential and cannot be achieved by a
normal clean Git commit. Provenance is instead established by generator commit X, unchanged
contract/config hashes, and fresh deterministic reproduction at Y.

## Validation and release gate

Before committing Y:

```powershell
git diff --name-only
.venv\Scripts\python.exe -m pytest -p no:cacheprovider
.venv\Scripts\python.exe -m ruff check --no-cache .
.venv\Scripts\python.exe -m src.run demo --out-dir <unique-temp-a>
.venv\Scripts\python.exe -m src.run demo --out-dir <unique-temp-b>
```

Confirm that only the intended synthetic fixture changed, all required JSON is readable, manifest
counts and input/config/contract hashes reconcile, canonical `top_gaps.json` and rank tuples match
the supplied fixture and both temporary runs, and IDs/quotes/verification remain valid. Then rerun
the complete read-only `release-evidence` gate against `examples/demo` from clean commit Y.

Never stage or publish `data/raw/`, `data/processed/`, or real-run `out/` artifacts. Do not use
`scripts/verify.ps1` for this release check because it writes into repository `out/`. The only
publishable data in this handoff is the unmistakably synthetic ExamplePress fixture.
