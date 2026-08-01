# REQ-D-12 — the evidence panel caps at 12 quotes with no way to see the rest

**Filed by:** block-d
**Date:** 2026-08-01
**Owner:** lead (`report.py`)
**Size:** one JS block, `report.py` lines ~856–877. **No new CSS** — reuses the existing `.btn`.

## The problem, on the demo surface

The evidence panel renders `f.proof.slice(0, 12)` and then prints:

> Showing 12 of 137 verified quotes.

There is no control to see the other 125. On the strongest finding that reads
*"Showing 12 of 843"*. Evidence depth is the single best thing this project has,
and the panel currently states the number while hiding the substance — a judge
who asks "can I see them?" gets no.

## Patch

Replace the block starting `f.proof.slice(0, 12).forEach(function (p) {` through
the closing `}` of the `if (f.proof.length > 12)` guard:

```javascript
      var quoteBox = el("div");
      panelBody.appendChild(quoteBox);
      var renderQuote = function (p) {
        var meta = el("div", "qmeta");
        meta.appendChild(el("span", null, p.id));
        if (p.rating) {
          meta.appendChild(el("span", "stars",
            "★".repeat(Math.max(0, Math.min(5, p.rating)))));
        }
        if (p.date) meta.appendChild(el("span", null, p.date));
        meta.appendChild(el("span", null, "verified"));
        quoteBox.appendChild(meta);
        if (p.span) {
          quoteBox.appendChild(el("div", "quote", p.span));
        } else {
          quoteBox.appendChild(el("div", "quote redacted",
            "Quote withheld in the public export (unresolved corpus licence). The signal ID " +
            "above resolves to the verified span in the run artifact."));
        }
      };
      f.proof.slice(0, 12).forEach(renderQuote);
      if (f.proof.length > 12) {
        var note = el("p", "note",
          "Showing 12 of " + f.proof.length + " verified quotes. Every cited ID is in the run " +
          "artifact; excerpts are capped because the review corpus has an unresolved licence.");
        var more = el("button", "btn", "Show all " + f.proof.length + " quotes");
        more.type = "button";
        more.addEventListener("click", function () {
          f.proof.slice(12).forEach(renderQuote);
          note.textContent = "Showing all " + f.proof.length + " verified quotes.";
          more.remove();
        });
        panelBody.appendChild(note);
        panelBody.appendChild(more);
      }
```

## Why it is shaped this way

**A `quoteBox` container, not `panelBody` directly.** The expanded quotes must
land above the note and the button. Appending to `panelBody` on click would put
them *after* both, so the note would end up stranded mid-list. The container
fixes the insertion point without any `insertBefore` arithmetic.

**`renderQuote` is the existing loop body, extracted verbatim.** Nothing about
how a quote renders changes, so the redaction branch, the star rating and the
`verified` chip behave identically on the newly revealed rows. That matters: the
`public` profile must keep withholding text after expansion.

**`.btn` already exists** at line 545 with hover and focus states, so this adds no
CSS and inherits the page's design.

**Still `textContent` throughout.** `el()` sets `textContent`, never `innerHTML`,
so a review containing a script tag or an image tag still renders as characters.
Expanding the list does not widen that surface — worth stating explicitly since
this touches the one place untrusted review text reaches the DOM.

## Suggested follow-up, not requested here

At 843 quotes the expanded panel is long. If that reads badly, cap the expansion
(say 100) and keep the note honest — *"showing 100 of 843"* — rather than
removing the button. Block-d has not measured how it feels at that length.

## Verify after applying

```
python report.py --artifacts <run> --out report.html --profile internal
```

Open a finding with more than 12 cited signals, click the button, confirm the
extra quotes appear **above** the note, the note updates, and the button
disappears. Then rebuild with `--profile public` and confirm the revealed rows
still say *withheld*.
