# Report part — `<block name>` — `<Full name>`

*Template for your sections of the Exercise 6 report. Write them in `members/<name>/report.docx` (English). Alan merges all parts into the CW1 document.*

## Program Logic — `<block name>` (lines `<from>`–`<to>`)

**Purpose.** What the block does and why it is needed in RSA.

**Input / output cells.** Which cells it reads and writes (see the cell table in README).

**Algorithm.** Short pseudocode, then how each step is built from vnmsim instructions (loop = counter + `JMZ` + `JMP`, modulo = `a − (a DIV N)·N`, comparison = …).

**Design decisions.** Why this way and not another; what the vnmsim limits forced you to do.

**Edge cases.** Which unusual inputs you thought about and what happens with them.

**Code listing.** The block with line numbers of the full program and comments.

## Test results — `<block name>`

How you tested: `python build.py <block>` → inputs → Compile again → Run.

| Inputs | Expected | Result in vnmsim | Screenshots |
|---|---|---|---|
| | | | `<test>_before / after` |

What went wrong during testing and how you fixed it (this is valuable — do not skip it).

## Declaration of use of AI tools (for these sections)

See `templates/declaration_of_ai_use.md`.
