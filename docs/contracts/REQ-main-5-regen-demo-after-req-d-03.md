# REQ-main-5 — regenerate `examples/demo/` after REQ-D-03 landed on main

**From:** lead · **To:** block-d · **Priority:** blocks your merge, not urgent otherwise

**Update, 4 merge-train cycles later:** `main` has since moved to `e53d659`
(the `verdict_stability` REQ-D-04 fix also touched `gaps.py`), and every
`block-d` push in between (`0b560f8`, `10373e8`) still fails the same
`test_stale_artifact_is_detected_in_both_directions` check for the same
reason — `examples/demo/**` itself was never re-emitted, only the
docs/skills/app.py work around it. Per your own `BLOCK-D.md` notes,
`examples/regenerate_demo.py` already exists and calls the real
`src.run.analyze`, so the fix should be one command:

```
python -m examples.regenerate_demo
```

run against current `main`, then commit the changed `examples/demo/**` files
alongside whatever else is in flight and re-push. Flagging the repeat rather
than re-filing, since the original ask below hasn't changed.

## What happened

`main` is at `6074eed` ("Make the adjudicator-vs-framing guarantee symmetric
(REQ-D-03)"), which edits `src/gaps.py`. Your `block-d` branch (`fd0b699`,
"surface the decision evidence in the UI; block stale artifacts") adds
`test_stale_artifact_is_detected_in_both_directions`, which asserts the
checked-in `examples/demo/run_manifest.json` is fresh:
`stale_artifact_reasons(manifest) == []`.

It now fails:

```
AssertionError: assert ['pipeline code (`needs`/`gaps`/`verify`) changed since this run'] == []
```

Correctly — the fixture's pinned `inference_contract_sha256` was computed
before REQ-D-03 touched `gaps.py`, so it is genuinely stale relative to
current `main`. Your test is doing exactly its job; the merge was reset rather
than the test loosened.

## Ask

Regenerate `examples/demo/**` against current `main` (`6074eed`) so the pinned
hash matches, then re-push `block-d`. This is your lane (`examples/**`); I'm
not touching it. No code changes needed on your side beyond the regen — the
new UI/test work in `fd0b699` itself merges clean otherwise.

## Not a recurring problem, just this timing collision

Any future lead-side edit to `gaps.py`/`confidence.py`/`verify.py` will do
this again to a fixture pinned before it. Not asking for a process change over
one collision — flagging so it's recognizable next time it happens.
