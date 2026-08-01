# Brand marks

Owned by **block-d** (`examples/**` per the `CLAUDE.md` lane table). Nothing here is
demo-fixture data — if the lead prefers brand assets outside `examples/`, move the
directory; only `app.py` and `docs/SLIDES.md` reference it.

## The mark — "the unsaid"

A speech bubble with a **bubble-shaped hole punched through it**. What users said is the
solid shape; what they meant is the void inside it — the same shape, never filled.

| File | Use |
|---|---|
| `logo.svg` | Primary. Single path, `fill-rule="evenodd"`, `currentColor`. |
| `logo-icon.svg` | Square app/favicon form, 64×64, heavier so the void survives 16px. |

## Why it is one path and one colour

The inner bubble is a **hole**, not a second shape stacked on top. That means:

- it works on any ground — light, dark, a photo, a washed-out projector;
- it needs no accent colour, so it cannot die when a beamer eats the ambers;
- `currentColor` lets the host set it, so the Streamlit header and a slide can differ
  without a second file.

Do not fill the inner bubble to "fix" it at small sizes. The void is the subject.

## Using it

**In a slide deck** — drop `logo.svg` in and set the text colour; it inherits.

**In HTML/Streamlit** — inline it. `st.image()` on an SVG loses `currentColor`, so the
app embeds the path directly and sets the colour in CSS.

**Clear space** — leave at least the height of the inner bubble's tail on every side.
The mark reads by its silhouette, so crowding it destroys the effect.

## Sizes checked

Legible down to **18px**. Below that the inner void closes up; use `logo-icon.svg`,
whose proportions are drawn for it.
