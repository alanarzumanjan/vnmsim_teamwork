# Self-Evaluation — Danila Petrikovs (4602BDA)

*Draft — rewrite in your own words and change the scores if you disagree before putting it into the CW1 document (Exercise 6 → Self-Evaluation).*

My part: key-generation block (lines 5–39), step-limit measurement, square-and-multiply optimization experiment, report sections (key generation, optimization, summary LLM log).

---

## Originality — 4 / 5

**How unique was our chosen problem?** Full RSA, including generating the private key, on a machine with one register is far from the usual vnmsim exercises. Key generation is the part people usually skip — they hard-code D. In our program D is computed from P, Q and E, so any valid key can be tested.

**Did the LLM collaboration lead to more creative solutions?** Partly. The idea of RSA came from the team's earlier LLM session (Alan's log). In my block the LLM chose a simple search, which is not creative, but it suggested the square-and-multiply experiment and the parity trick 2·(K DIV 2) − K.

**What makes our solution stand out?** The program detects when no key exists (Z = −2) instead of looping forever.

---

## Complexity — 4 / 5

**How challenging was the problem within vnmsim constraints?** My block needed a loop with two exits, modulo built from DIV and MUL, two equality tests built from SUB and JMZ, and a jump out of the middle of the loop to another block by absolute line number.

**Did LLM assistance allow us to tackle a more complex problem?** Yes: without the emulator I would not have tested 7 788 key combinations, and the optimization experiment would probably not exist.

**How did the collaboration enhance my understanding of vnmsim?** `<your own example: e.g. why D = F is needed, how JMZ replaces every comparison>`

---

## Solution Quality — 4 / 5

**Efficiency and effectiveness.** The block uses 28 of 35 lines, passes all 4 block tests and all 8 final tests; the longest test takes 943 steps, far below the measured step limit of 500 000 instructions.

**How did LLM input improve the solution?** The D = F stop condition and the exhaustive emulator testing.

**What could be optimized further?** Extended Euclidean algorithm instead of searching D; square-and-multiply in the encryption/decryption blocks (415 → 140 steps for D = 27) if the line ranges were made larger.

---

## LLM Co-development Skills — 2 / 5

**How effectively did I use the LLM as a co-developer?** Honestly: **the LLM wrote the code of my block and the optimization**; I gave it the task and the team README and checked the results in vnmsim. The assignment wants the LLM as an advisor, so I do not give myself more than 2–3.

**Did I keep critical thinking?** `<an example of something you checked or rejected yourself>` — e.g. the optimization was not put into other people's blocks because it did not fit the line map.

**Which co-development strategies worked best?** Giving the LLM the full team README and the repository, so it followed our conventions from the start; asking for tests with concrete expected values.

**What would I do differently next time?** Write the loop myself first and use the LLM only to review it and to build the emulator for testing.

---

## Next steps

- Implement the extended Euclidean algorithm in vnmsim myself.
- Rework the line map so square-and-multiply fits, and compare T-states in the real simulator.
