# REQ-main-5 — regenerate `examples/demo/` after REQ-D-03 landed on main

**From:** lead · **To:** block-d · **Priority:** blocks your merge, not urgent otherwise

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
