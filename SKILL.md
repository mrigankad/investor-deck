---
name: investor-deck
description: |
  Builds a 10 to 14 slide startup investor deck in Paper at 1920x1080: problem, solution, why now, bottom-up market, product, traction, business model, competition, go-to-market, team with roles, and the ask with use of funds.
  Takes numbers only from the founder, tags each one with its source or "founder data", and runs a checker that lints the outline.
  Use when someone says "investor deck", "pitch deck", "seed deck", "fundraising deck", "deck for investors", or asks for slides to raise money.
metadata:
  version: "1.0.0"
---

# Investor deck

## Why it exists
Investor decks fail in predictable places. The market slide shows a big top-down number with no customers behind it. The traction slide has a number nobody can trace. Each slide carries three messages, so the reader remembers none. The ask does not say what the money buys. A deck that forces one message per slide, a bottom-up market, a source on every number, and a use-of-funds table that adds to 100 is faster for an investor to read and harder to dismiss.

Two things separate a usable deck from a pretty one:
- **Traceable numbers.** Every number is either from a named source or tagged as founder data. The investor can ask where it came from, and the founder has an answer.
- **One message per slide.** The headline is the message, under 12 words. The body only supports it.

## Working rules
- Numbers come only from the founder. Never estimate, round up or invent a market size, growth rate, price or customer count. If a number is missing, leave the slot and ask.
- Every number in the deck is tagged. Use `[source: name, date or page]` for third-party data and `[founder data]` for numbers the founder gave. The tags become small footnotes on the slide and never sit in the headline body text.
- The deck is 10 to 14 slides. The required slides are problem, solution, why now, market, product, traction, business model, competition, go-to-market, team and ask. A cover slide is optional and counts toward the total.
- The market is built bottom-up: count of customers, times price per customer, times adoption or share. A top-down figure can appear only as a cross-check.
- Team slides name roles and what each role has done. Do not invent credentials. Advisors are named only with the founder's permission.
- Plain words. No em or en dashes in any slide text. No monospace display type. Use the fonts Paper reports for the file.
- Do not add a slide for something the founder did not ask about. Fewer, stronger slides beat padding to 14.
- The deck is the short version. Detail belongs in a data room the founder controls, and the deck links to it rather than repeating it.
- Keep the source list in a file beside the deck. Each tag in the deck should match a line in that file, so the founder can answer a question on the day.
- Speak to the reader, not to the room. Headlines are written for someone reading the deck alone, after the meeting.

## How to work
1. **Collect the facts first.** Ask for the company one-liner, the problem, the customer, the price, the pilot or revenue numbers, the round size and the use of funds. Ask for sources for any third-party number. Ask at most three questions in one message, then draft with `[MISSING: ...]` markers for what is still unknown.
2. **Write the outline as markdown** using `references/outline-format.md`. One `## slide type` heading per slide, a `Headline:` line, and bullets. Keep headlines under 12 words.
3. **Write the message of each slide.** Put the one message in the headline. Check it reads as a claim, not a label. Use `references/slide-messages.md` for the test on each slide.
4. **Build the market bottom-up.** Fill the customer count, price and adoption lines using `references/numbers-and-sources.md`. Multiply them, check the product matches the headline.
5. **Tag every number.** Walk the outline line by line. Any digit without a tag is a FAIL.
6. **Save the outline** as `deck.md` and run `python -I scripts/check_deck.py deck.md`. Fix every FAIL. Decide each WARN and write down why you kept it.
7. **Fix and run again** until there are no FAILs and the score is at least 90.
8. **Build the deck in Paper.** Call `mcp__paper__get_guide` with topic `paper-mcp-instructions` first. Create one artboard per slide at 1920x1080. Write each slide with `write_html`. Put the headline at the top, the body under it, and the source tags as a footnote line at the bottom. Keep rows dense, 32 to 40 px, and do not stretch rows to fill space.
9. **Screenshot and review every slide.** Call `get_screenshot` on each artboard. Look for clipped text, headlines that wrap to three lines, and tags that overlap the body. Fix each one, then take the screenshot again.
10. **Export and close.** Call `export` for the slides and `finish_working_on_nodes` when done. Report the checker score with the deck.

## Output spec
- `deck.md` (or `deck.json`) with a `# Company` line and one `## slide type` section per slide, in this order: cover (optional), problem, solution, why now, market, product, traction, business model, competition, go-to-market, team, ask.
- Each slide has a `Headline:` line and up to five bullets.
- Paper: one 1920x1080 artboard per slide, named by slide type and number. Footnote line with source tags at the bottom of each slide.
- Checker output: slide count, score, and any WARN kept with one sentence each on why.

## Worked example
Input from the founder: a seed-stage company selling vibration-sensor fault ranking to rail depots. Pilot at three depots, 34 flagged faults, 31 confirmed. Price 85,000 dollars per depot per year. Raising 2.5 million dollars.

Market, built bottom-up:

| Input | Value | Tag |
|---|---|---|
| Customers | 1,200 depots in the operator network | `[source: operator network list]` |
| Price | 85,000 dollars per depot per year | `[founder data]` |
| Adoption | 25 percent in five years, so 300 depots | `[founder data]` |
| Result | 1,200 x 85,000 = 102 million dollars market; 300 depots = 25.5 million a year | derived |

Headline: "Depot maintenance is a 102 million dollar market". The top-down figure from a report is not used on the slide unless it is tagged with its source and shown as a cross-check.

The full outline is in `scripts/examples/deck.sample.md`. It scores 100. The bad sample in the same folder scores in the 30s.

## 1. One message per slide
Before: a problem slide with seven bullets about pain, cost, teams, data and the market.
After: "Depot crews find faults after the train is late." Three bullets, each supporting that one message.
Five points is the most the checker allows before it warns.

## 2. Headlines are claims under 12 words
Before: "Our market is changing and customers have big pain points that we are uniquely positioned to address for the future" (20 words, no claim).
After: "Depot crews find faults after the train is late" (9 words, one claim).
A headline of 12 words or more is a FAIL. A two-word label like "Traction" or "Features" is a WARN.

## 3. Every number has a tag
Before: "Customers lose 30 percent of their time to manual work."
After: "Customers lose 30 percent of their time to manual work. [source: depot time-study, 14 sites, May 2026]"
A number with no tag is a FAIL in any slide, including the headline.

## 4. Source tags name something the investor can ask for
Before: `[source: industry report]`
After: `[source: operator annual report 2025, section on delay causes]`
A tag that cannot be found in an afternoon will not survive diligence.

## 5. Founder data is labelled, not dressed up
Before: a pilot result written as if it were audited.
After: "34 faults flagged, 31 confirmed on inspection. [founder data]"
Use the tag for any number the founder reports from their own records. The tag tells the reader the number has not been checked by someone else.

## 6. The market is bottom-up
Before: "The industry spends 5 billion a year on maintenance, so the opportunity is large."
After: "1,200 depots x 85,000 dollars per year = 102 million dollars. [founder data for price, source for depot count]"
The checker looks for a customer count, a price and an adoption or share on the market slide. Missing any of the three is a FAIL.

## 7. Adoption is a stated assumption
Before: "We will capture a strong share."
After: "25 percent of depots within five years, about 300 depots. [founder data]"
An adoption figure with no percentage or count is not a number an investor can test.

## 8. Traction shows the numbers that exist
Before: "Great feedback from many customers."
After: "3 depots have run the pilot since March 2026. 91 percent of flags confirmed. [founder data]"
If the company is pre-revenue, say so plainly on the traction slide and name the next proof point. Do not stretch a pilot into a customer count.

## 9. Business model shows price and margin
Before: "Customers pay a subscription."
After: "Licence: 85,000 dollars per depot per year, billed annually. Gross margin 82 percent. [founder data]"
A business model slide with no price or margin number gets a WARN.

## 10. Competition names what customers use today
Before: "No one else does this."
After: "Customers use paper logs and supervisor memory today. Fleet software tracks work orders but does not read sensor traces."
Name at least three alternatives, including the non-software option the customer uses now.

## 11. Team slides show roles and proof
Before: "Strong team with deep experience."
After: "CEO: former depot operations manager, 12 years in rail maintenance. [founder data]"
At least one role must be named. Three roles is the usual minimum the checker expects. Do not invent credentials or logos.

## 12. The ask states an amount and the use of funds adds to 100
Before: "We are raising to grow."
After: "Raising 2.5 million dollars. Use of funds: 50 percent engineering, 30 percent field pilots, 20 percent sales."
If the percentages do not add to 100, the checker fails the deck. Use of funds can sit on the ask slide or on its own slide.

## 13. Go-to-market names the first customer
Before: "We will sell to enterprises across all regions."
After: "Start with the three pilot depots and their operator group. Sell through the maintenance director, with a 90-day paid pilot."
A go-to-market slide with no first customer is a WARN and usually a sign the market is too wide.

## 14. Build the slide, then check it
A slide that looks finished in outline can still clip in Paper. Headlines that wrap to three lines, a tag that overlaps the body, or a table with stretched rows all weaken the deck. Review every screenshot and fix each one before export.

## When not to act
- The user wants a one-page summary, a teaser, or an email. Write those in text. A deck is the wrong shape for them.
- The founder has no pilot, revenue or customer data. Build the deck with the honest stage and the first proof point, and say so. Do not fill traction with market figures.
- The user asks for a market size with no customer count, price or source. Ask for those three inputs. Do not produce a top-down figure.
- The request is to lift competitor numbers from a site or a deck. Use only what is public and tag each figure with its source.
- The deck is for a regulated offer or a public listing. Use the company's counsel-approved template, and use this skill only for structure and checks.

## What to return
- The outline as `deck.md`, or the path to it.
- The checker score, for example "Score: 96/100", and each WARN kept with one sentence on why.
- The Paper artboard names, one per slide, and the export location.
- A list of every `[MISSING: ...]` marker the founder still has to fill.
- The use-of-funds table, so the total can be checked at a glance.

## References
- `references/outline-format.md`: the markdown layout the checker reads, the JSON equivalent, slide type names, and the Paper build rules.
- `references/slide-messages.md`: the message test for each of the 12 slide types, with a good and a bad headline for each.
- `references/numbers-and-sources.md`: how to tag numbers, how to build the bottom-up market, traction and use-of-funds math, and what counts as a source.
- `scripts/check_deck.py`: dependency-free checker for `.md` and `.json` outlines. Run `python -I scripts/check_deck.py deck.md`. Samples are in `scripts/examples/`.
