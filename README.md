<p align="center"><img src="assets/logo.png" width="88" alt="investor-deck logo"></p>
<h1 align="center">investor-deck</h1>
<p align="center">Builds a 10 to 14 slide investor deck in Paper, one message per slide, numbers only from the founder.</p>
<p align="center"><a href="https://github.com/mrigankad/investor-deck/releases"><img src="https://img.shields.io/github/v/release/mrigankad/investor-deck?color=111111&label=release" alt="release"></a> <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-111111" alt="MIT"></a> <img src="https://img.shields.io/badge/python-3.8%2B-111111?logo=python&logoColor=white" alt="python"> <img src="https://img.shields.io/badge/Claude%20Code-skill-111111?logo=anthropic&logoColor=white" alt="Claude Code skill"></p>
<p align="center"><img src="assets/hero.png" alt="investor-deck"></p>
## What it does
Builds a 10 to 14 slide startup investor deck in Paper at 1920x1080: problem, solution, why now, bottom-up market, product, traction, business model, competition, go-to-market, team with roles, and the ask with use of funds. Takes numbers only from the founder, tags each one with its source or "founder data", and runs a checker that lints the outline. Use when someone says "investor deck", "pitch deck", "seed deck", "fundraising deck", "deck for investors", or asks for slides to raise money.

## How it works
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

## Install
```sh
git clone https://github.com/mrigankad/investor-deck ~/.claude/skills/investor-deck
```
Restart Claude Code, then ask for it by name or run `/investor-deck`.

## Check the output
Every run ends with a checker pass. You can also run it yourself, no dependencies:
```sh
python scripts/check_deck.py scripts/examples/deck.bad.md
```

## The rules (14)
| # | Rule |
|---|---|
| 1 | One message per slide |
| 2 | Headlines are claims under 12 words |
| 3 | Every number has a tag |
| 4 | Source tags name something the investor can ask for |
| 5 | Founder data is labelled, not dressed up |
| 6 | The market is bottom-up |
| 7 | Adoption is a stated assumption |
| 8 | Traction shows the numbers that exist |
| 9 | Business model shows price and margin |
| 10 | Competition names what customers use today |
| 11 | Team slides show roles and proof |
| 12 | The ask states an amount and the use of funds adds to 100 |
| 13 | Go-to-market names the first customer |
| 14 | Build the slide, then check it |

Full rules with examples are in [SKILL.md](SKILL.md).

## Repo layout
| Path | What |
|---|---|
| `SKILL.md` | the skill Claude loads |
| `references/numbers-and-sources.md` | numbers and sources |
| `references/outline-format.md` | outline format |
| `references/slide-messages.md` | slide messages |
| `scripts/check_deck.py` | output checker |

## Part of a set
One of a family of Claude Code skills that ship with a checker and a designed README. See also [humanize](https://github.com/mrigankad/humanize).

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md).

## License
[MIT](LICENSE)
