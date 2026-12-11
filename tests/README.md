# Final tests — whole program (`P1_EX6_SAD.txt`)

How to run one test: paste `P1_EX6_SAD.txt` into vnmsim → **Compile** → type `P Q E X` into Memory Cells → **Compile again** → check the values in the Memory panel of the CPU view → **Run**.

| ID | P | Q | E | X | Expected N / D / C / Z | Emulator | vnmsim | Steps | Screenshots |
|---|---|---|---|---|---|---|---|---|---|
| T1 | 3 | 11 | 3 | 5  | 33 / 7 / 26 / 5   | ✅ | ✅ | 323 | `T1_before/after` |
| T2 | 3 | 11 | 3 | 0  | 33 / 7 / 0 / 0    | ✅ | | 323 | — |
| T3 | 3 | 11 | 3 | 32 | 33 / 7 / 32 / 32  | ✅ | | 323 | — |
| T4 | 3 | 11 | 3 | 11 | 33 / 7 / 11 / 11  | ✅ | | 323 | — |
| T5 | 5 | 11 | 3 | 7  | 55 / 27 / 13 / 7  | ✅ | ✅ | 943 | `T5_before/after` |
| T6 | 3 | 11 | 3 | 33 | 33 / 7 / – / −1   | ✅ | ✅ | 136 | `T6_before/after` |
| T7 | 3 | 11 | 3 | −1 | 33 / 7 / – / −1   | ✅ | | 130 | — |
| T8 | 3 | 11 | 5 | 5  | 33 / – / – / −2   | ✅ | ✅ | 323 | `T8_before/after` |

**Emulator** — Python emulator of the vnmsim instruction set; every test matched the expected values. **vnmsim** — fill in ✅ after the run in the real simulator; T1, T5, T6 and T8 were run in vnmsim by Alan; screenshots in `members/alan/screenshots/T*_before/after.png`.

Block tests are in each member's folder: validation and encryption — `members/alan/`, key generation — `members/danilina/`, decryption — `members/alan/` (`D_C8_*`, `D_C26_*`, `D_C11_*`).
