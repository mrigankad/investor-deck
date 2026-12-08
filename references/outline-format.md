# Outline format

The checker reads one outline file per deck. Write it as markdown while drafting, and keep the same content as JSON if another tool needs it.

## Markdown layout

```markdown
# Company name

## cover
Headline: Fernhollow Labs: fault prediction for rail depots

## problem
Headline: Depot crews find faults after the train is late
- Faults are logged on paper, and repairs wait for a supervisor to read the sheet. [source: depot interviews, 14 sites, May 2026 notes]
- Crews rarely see the sensor trace that would show the fault was developing.
```

Rules the parser follows:
- The first line that starts with `# ` (one hash, space) is the company name.
- Each `## ` heading starts a slide. A number before the name is allowed: `## 3. traction` or `## Slide 3: traction`.
- A line starting `Headline:` (any case) sets the headline. Use one per slide.
- Lines starting `- ` or `* ` under a slide are points. Keep each point to one claim.
- Blank lines and other text are ignored. Put notes outside the slide headings if you need them.

## JSON layout

```json
{
  "company": "Fernhollow Labs",
  "slides": [
    {
      "type": "problem",
      "headline": "Depot crews find faults after the train is late",
      "points": [
        "Faults are logged on paper, and repairs wait for a supervisor to read the sheet. [source: depot interviews, 14 sites, May 2026 notes]"
      ]
    }
  ]
}
```

The `type` value is normalised the same way as a heading. `why_now`, `why now` and `Why now` all become `why_now`.

## Slide type names

| Type | Required | Aliases the checker accepts |
|---|---|---|
| cover | no | title, intro |
| problem | yes | |
| solution | yes | |
| why_now | yes | why now, whynow |
| market | yes | market size, tam |
| product | yes | |
| traction | yes | |
| business_model | yes | business model, model |
| competition | yes | competitors, competitive landscape |
| go_to_market | yes | go to market, gtm |
| team | yes | roles, the team |
| ask | yes | the ask, raise |
| use_of_funds | no | use of funds, funds |

`use_of_funds` may be a separate slide. If it is not, put the percentage split on the ask slide. The checker reads percentages from both.

## Tags

- `[source: name, date or page]` for any third-party number. An empty value, `TBD`, `?`, `TODO` or `TBA` counts as no source.
- `[founder data]` for any number the founder gave. The tag is case-insensitive.
- Any digit in a headline or point, including years and slide references, needs one of the two tags.

## Checker output

Each line starts with `OK`, `WARN` or `FAIL`. The last line gives the score:

```
Score: 100/100 (OK 35, WARN 0, FAIL 0)
```

Score is OK count plus half the WARN count, divided by all checks, times 100. The script exits 0 whatever it finds.

## Paper build rules

The outline becomes slides in Paper. These rules are for the build step only, not the checker.

- Artboard size 1920x1080, one per slide.
- Artboard name: the slide type and number, for example `03 why now`.
- Headline at the top in the display face from `get_font_family_info`. Body text under it in the text face.
- Source tags go in one footnote line at the bottom, in a smaller size but never under 14 px.
- Points sit in rows at 32 to 40 px. Do not stretch rows to fill a slide. If a slide looks empty, the content is short, so cut the slide or tighten the layout.
- No filler images. Use the company logo only if the founder supplied it.
- Take `get_screenshot` of every artboard before export.
