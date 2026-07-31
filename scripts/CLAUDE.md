# scripts/ — operational helpers

Owned by **block-a** (Codex), except `whoami.ps1`, which the lead maintains as
part of the coordination layer.

## Rules

1. Scripts are conveniences, never load-bearing: the pipeline must stay fully
   runnable with plain `python -m src.ingest` / `python -m src.run` commands.
   If a script becomes required for correctness, that logic belongs in `src/`.
2. Nothing here may write to `out/` in a way that masquerades as a real run —
   `verify.ps1` once copied the synthetic fixture into `out/`, which made the
   app open on fake data with no banner. Any script that stages demo artifacts
   must leave `run_manifest.json`'s `mode` intact.
3. No secrets in scripts, ever — tokens come from the environment / `.env`.
4. PowerShell scripts target Windows PowerShell 5.1 (no `&&`, no ternary).
