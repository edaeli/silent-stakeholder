# Contract requests

Frozen files (`src/schema.py`, `src/config.py`, `src/llm.py`, `src/io_utils.py`,
`pyproject.toml`) are changed by the integration lead only.

Need one changed? **Do not edit it.** Create `REQ-<block>-<n>-<slug>.md` here
stating the field/behaviour, its type and default, why you need it, and which
artifacts it appears in. Commit it and keep working around it — carry the value
in an existing `dict[str, Any]` field until the change lands.

A uniquely-named new file can never conflict. That is the point.

`src/schema.py` uses `extra="forbid"`, so a producer that emits a field the schema
does not know about **crashes the consumer**. Schema changes land first,
everywhere, before anyone emits the new field.
