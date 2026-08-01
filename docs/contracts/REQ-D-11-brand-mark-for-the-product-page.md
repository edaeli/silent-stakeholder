# REQ-D-11 — drop the brand mark into `report.py`'s masthead

**Filed by:** block-d
**Date:** 2026-08-01
**Owner:** lead (`report.py` is not in block-d's lane)
**Size:** two edits, both inside the existing template string. No new files, no imports.

## Why this is a request and not a commit

`report.py` is the product surface — its own docstring makes the case better than
this REQ could: *"Streamlit is an excellent analyst tool and a poor product
surface … the explorer will always read as a notebook."* Agreed, and that is why
the mark belongs here rather than only on `app.py`, where block-d already
shipped it.

`report.py` is not in the block-d lane table, so this is a patch to apply, not a
change to merge.

## The mark

A speech bubble with a bubble-shaped hole punched through it: **what users said
is the solid shape; what they meant is the void inside it — same shape, never
filled.** One path, `fill-rule="evenodd"`, so the inner bubble is a *hole* rather
than a stacked shape. It therefore inherits `currentColor`, needs no second
colour, and cannot wash out on a projector.

Source of truth and clear-space notes: `examples/brand/` (block-d owned).
Square/favicon form: `examples/brand/logo-icon.svg`.

## Patch 1 — the masthead, currently line 638

The placeholder is already there and already positioned, which is why this is
cheap:

```html
<!-- before -->
<div class="mark"><span></span> The Silent Stakeholder</div>

<!-- after -->
<div class="mark"><svg viewBox="0 0 100 88" role="img" aria-label="The Silent Stakeholder"><path fill="currentColor" fill-rule="evenodd" d="M8 12 h84 a6 6 0 0 1 6 6 v40 a6 6 0 0 1 -6 6 h-46 l-16 16 v-16 h-22 a6 6 0 0 1 -6 -6 v-40 a6 6 0 0 1 6 -6 z M34 28 h34 a4 4 0 0 1 4 4 v14 a4 4 0 0 1 -4 4 h-14 l-9 9 v-9 h-11 a4 4 0 0 1 -4 -4 v-14 a4 4 0 0 1 4 -4 z"/></svg> The Silent Stakeholder</div>
```

## Patch 2 — the CSS, currently lines 422–424

```css
/* before */
.mark span { width: 9px; height: 9px; border-radius: 2px; background: var(--accent);
             transform: rotate(45deg); transition: transform var(--dur-slow) var(--ease); }
.mark:hover span { transform: rotate(225deg); }

/* after */
.mark svg { width: 23px; height: 20px; flex: 0 0 auto; color: var(--accent);
            transition: opacity var(--dur-slow) var(--ease); }
.mark:hover svg { opacity: .7; }
```

`color: var(--accent)` keeps the lead's existing accent decision — the path uses
`currentColor`, so swapping to `inherit` makes it follow the masthead text
instead. Either reads well; accent is the smaller change.

The rotate-on-hover is dropped deliberately: spinning a speech bubble reads as a
loading state. Opacity keeps the affordance without the wrong signal.

## Checks after applying

- Both themes — the mark is `currentColor`, so the theme toggle already covers it;
  confirm the void stays legible on the dark ground.
- The masthead is `position: sticky` at `height: 54px`; a 20px mark clears it.
- Rebuild and eyeball: `python report.py --artifacts <run> --out report.html`.
- No new network request: the path is inline, so the "opens with the network
  unplugged" property is unchanged.

## Not requested here

Block-d did **not** put this in `examples/product-page/index.html`, which is
block-d owned and carries its own placeholder svg. Say the word and it goes in
there too; it was left alone to keep this one decision in one place.
