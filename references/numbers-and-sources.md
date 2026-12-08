# Numbers and sources

Investors read the numbers first. Every number in the deck has to survive the question "where did that come from?" This file covers how to tag numbers, how to build the market, and the math the checker checks.

## What counts as a number
Any digit in a headline or a point. That includes years, percentages, counts, prices, slide references and version numbers. A year used as a date ("since March 2026") is a number and needs a tag.

Words are not checked: "three depots" passes without a tag. Write the digit form when the number is data, because a reader scans digits faster.

## The two tags

| Tag | Use for | Example |
|---|---|---|
| `[source: ...]` | Third-party data: a report, a registry, a regulator, a public filing, a price list, a published survey | `[source: operator annual report 2025, section on delay causes]` |
| `[founder data]` | Anything the founder measured, counted, priced or decided | `[founder data]` |

A source tag names something the investor can get: the document and the section, the registry and the date, the interview count and the month. "Industry report" is too vague to pass diligence.

A source tag with "TBD" or an empty value does not count. The checker treats it as untagged.

## Founder data
Use it for:
- pilot results, revenue, customer counts the founder reports
- prices the founder has set or quoted
- the round size and the runway
- the team's years of experience
- internal estimates the founder is willing to stand behind

Do not use it to launder a number the founder cannot support. If the founder cannot say where a figure came from, it is not a number for the deck yet. Leave `[MISSING: ...]` and ask.

## Bottom-up market
The market slide has three inputs. The checker looks for each one as a point with a digit.

1. **Customers.** The count of buyers the company can reach. Name the unit: depots, hospitals, fleets, sites, seats. Source it if it is third-party data.
2. **Price.** What one customer pays per year or per unit. Founder data if it is the company's price. Source it if it is a market rate.
3. **Adoption or share.** The percentage or count the company expects to win, within a stated time. Founder data, always, because it is an assumption.

Then the product:

```
customers x price per customer = total addressable market per year
customers x adoption x price   = obtainable revenue at that point in time
```

Worked example:

| Line | Value | Basis |
|---|---|---|
| Customers | 1,200 depots | operator network list |
| Price | 85,000 dollars per depot per year | three pilot quotes |
| TAM | 102 million dollars per year | 1,200 x 85,000 |
| Adoption | 25 percent in five years, 300 depots | founder assumption |
| Obtainable | 25.5 million dollars per year | 300 x 85,000 |

The headline can use the TAM. The adoption line shows the investor the number the company can actually plan around.

A top-down figure ("the industry spends 5 billion") can sit in a footnote as a cross-check. It cannot replace the bottom-up figure.

## Traction
Strongest real number first. Order of preference:
1. Paying customers and revenue
2. Pilots with a signed or written next step
3. Pilots run and results measured
4. Waitlist or interest, with the count and how it was collected

Pilots with no next step are weak traction. Say so if the next step is not written yet. Do not describe a conversation as a pilot.

Percentages on traction are easy to check. "91 percent" of 34 flags is 31 confirmed. Show the count with the percentage so the arithmetic can be done in the room.

## Use of funds
Percentages must add to 100. The checker sums every percentage it finds on the ask and use-of-funds slides and fails the deck if the total is not 100, within half a point.

Example:

```
Use of funds: 50 percent engineering, 30 percent field pilots, 20 percent sales. [founder data]
```

Sum: 50 + 30 + 20 = 100. Pass.

If a category is a count and not a percentage, convert it to a percentage in the same line or leave the split out and say so. A split with a percentage on one line and a dollar amount on another invites the investor to check the arithmetic, and the checker will not follow it.

## Round and runway
Round size with the currency, the runway in months, and the milestone the money reaches. Runway and milestone are the same claim seen from two sides: 18 months of runway should reach a stated milestone, such as "12 depots live".

## Price and margin
Price per unit with the billing unit, then gross margin as a percentage. A business model slide with price and no margin is incomplete, and a margin with no price is unverifiable.

## Source hygiene
- Date every source. A 2019 figure in a 2026 deck needs its date in the tag.
- Prefer the original publisher to a secondary article that quotes it.
- Keep a source list in the working folder with a link or file path per tag. The deck does not carry the list, but the founder must have it on the day of the meeting.
- Never put a competitor's private figure in the deck, even if it came from a public conversation.
