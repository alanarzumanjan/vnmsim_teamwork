# LLM co-development log — Alans Arzumanjans

**LLM used:** Claude (Anthropic), claude.ai · **Shared session links:** `<add link if available>`
**My part:** validation block (lines 40–54), encryption block (lines 55–84), repository setup, report sections.

---

## Entry 1 — 2026-12-01 — Understanding Exercise 6

**Phase:** brainstorming
**Prompt (short):**
> Read the CW1 assignment and explain what Exercise 6 requires, whether it is a team task, and how it is graded.

**LLM answer (short):**
> Team task, 80% of CW1, four equal components (program, LLM documentation, individual self-evaluation, team presentation). Listed all phases and deliverables, and pointed out missing info (team size, deadline).

**What we did with it:** accepted — used as a checklist for the whole project.
**How we verified:** re-read the assignment document ourselves.
**Verdict:** ✅ helpful

---

## Entry 2 — 2026-12-01 — vnmsim instruction set

**Phase:** brainstorming
**Prompt (short):**
> What instruction set does vnmsim have?

**LLM answer (short):**
> First answer was based on a public GitHub version of vnmsim (8 instructions, unsure about HLT/NOP and syntax). After I gave it the link to our course simulator, it read the built-in manual and corrected itself: 10 instructions (LOD, STO, ADD, SUB, MUL, DIV, JMZ, JMP, NOP, HLT), `#n` immediates, no indirect/indexed addressing, jumps by absolute line number.

**What we did with it:** accepted the corrected version only.
**How we verified:** checked against the Manual button in the simulator.
**Verdict:** ⚠️ partly — the first answer was a guess about a different version of the simulator.

---

## Entry 3 — 2026-12-01 — Choosing the problem

**Phase:** brainstorming / problem selection
**Prompt (short):**
> Suggest something really original for vnmsim.

**LLM answer (short):**
> Three ideas: RSA encryption, Monte Carlo estimation of π with a self-made random generator, and a tic-tac-toe winner detector using multiplication. Recommended RSA as the best balance of originality and reliability; warned that π may hit the simulator step limit.

**What we did with it:** team chose RSA (key generation + encryption + decryption).
**How we verified:** checked that every operation (power, modulo, comparison) can be built from the 10 instructions.
**Verdict:** ✅ helpful

---

## Entry 4 — 2026-12-01 — Comment syntax (unhelpful suggestion)

**Phase:** design
**Prompt (short):**
> Make a plan for three people.

**LLM answer (short):**
> The plan used `;` for comments in code examples (e.g. `STO T0 ; save a`), as in most assembly languages.

**What we did with it:** rejected — vnmsim's manual says only `//` starts a comment. The LLM found the mistake itself when it re-read the manual, and fixed the plan.
**How we verified:** vnmsim Manual + the example program in the simulator uses `//`.
**Verdict:** ❌ wrong — typical case of the LLM assuming "generic assembly" instead of this specific simulator.

---

## Entry 5 — 2026-12-02 — Team architecture

**Phase:** design
**Prompt (short):**
> How do three people work on one vnmsim program in a GitHub repository?

**LLM answer (short):**
> Jumps use absolute line numbers, so one inserted line breaks other people's jumps. Proposed one file per block, a fixed line range per block (padded with blank lines = NOP) and a `build.py` script that assembles the blocks and checks line limits, jump targets, unknown opcodes and `STO #n`.

**What we did with it:** accepted.
**How we verified:** ran `build.py` with an empty template and with intentionally broken code (unknown opcode, jump past the end) — it reported all errors.
**Verdict:** ✅ helpful

---

## Entry 6 — 2026-12-02 — Reviewing the architecture (LLM corrected its own design)

**Phase:** testing
**Prompt (short):**
> Check everything again: is the architecture correct and clear?

**LLM answer (short):**
> It wrote throw-away versions of all four blocks, ran them on a Python emulator of vnmsim and found two problems in its own earlier design: (1) testing one block on the full program fails once the key-generation block exists — it overwrites N and D and loops forever when P and Q are empty; (2) everyone committing the generated program file causes Git conflicts. Fixed with `python build.py <block>` (build only one block) and a git-ignored `build/` folder.

**What we did with it:** accepted.
**How we verified:** the emulator run showed the infinite loop (`LIMIT`) before the fix and correct results after it.
**Verdict:** ✅ helpful — but it shows the first design was not tested well enough.

---

## Entry 7 — 2026-12-03 — Validation and encryption blocks

**Phase:** coding
**Prompt (short):**
> Write my part (validation and encryption blocks) completely.

**LLM answer (short):**
> Wrote both blocks with comments:
> - validation: checks `0 ≤ X ≤ N−1` without a comparison instruction, using `(d + 1000) DIV 1000`, which is 0 only for negative `d` (for `|d| < 1000`);
> - encryption: loop `R = (R·X) mod N` repeated `E` times, modulo computed as `a − (a DIV N)·N`.

**What we did with it:** accepted. **The code of these two blocks was generated by the LLM** — declared in the Declaration of AI use.
**How we verified:** the LLM ran the blocks on a Python emulator: validation (X = −999, −1, 0, 1, 32, 33, 500, 999) and encryption (8 cases, compared with Python `pow(X, E, N)`), plus a full-program run with test versions of the other blocks (8/8 tests passed). Later all tests were repeated in the real vnmsim (see Entry 8).
**Verdict:** ✅ helpful, with a limitation: the sign trick only works for numbers with absolute value below 1000 (e.g. X = −2500 would not be caught). We documented this as an input constraint.
**Evidence:** `members/alan/screenshots/V_*` and `members/alan/screenshots/E_*`

---

## Entry 8 — 2026-12-04 — Testing in the real simulator (wrong instruction from the LLM)

**Phase:** testing
**Prompt (short):**
> Check my screenshots — is everything shown that is needed?

**LLM answer (short):**
> Found that my first screenshots were wrong: I had pasted a single block file instead of the built program (jumps pointed to lines that did not exist) and had not filled in N and E. After that, the encryption gave C = 1 instead of 26. The LLM noticed that the Memory panel of the CPU view showed E = 0 while the Memory Cells table showed E = 3, checked the simulator manual and found the cause: values are loaded only when Compile is pressed. Its own README instruction ("Compile → type inputs → Run") was wrong; it corrected it to "Compile → type inputs → Compile again → check the Memory panel → Run".

**What we did with it:** accepted; re-took all screenshots.
**How we verified:** re-ran every test — C = 8, 26, 32 for X = 2, 5, 32; Z = −1 for X = 33 and X = −1.
**Verdict:** ⚠️ partly — the original instruction was wrong, but the LLM found the error from the screenshots. Lesson: an emulator is not the real simulator; the user-interface details only showed up in real runs.
**Evidence:** `members/alan/screenshots/E_X2_*`, `E_X5_*`, `E_X32_*`, `V_X5_*`, `V_X32_*`, `V_X33_*`, `V_Xm1_*`

---

## Entry 9 — 2026-12-11 — Decryption block and final release (Sofiia's part)

**Phase:** coding / testing
**Prompt (short):**
> Sofiia did not deliver the decryption block and the final tests and is not reachable; the presentation is today. Do these parts.

**LLM answer (short):**
> Wrote `blocks/D_decrypt.txt` as the same loop as encryption (base C, exponent D, result in Z, jumps shifted by +30: 89 and 104), added a comment to every instruction of all four blocks, built the release `P1_EX6_SAD.txt` and ran all final tests T1–T8 on the emulator (all passed; longest T5 = 943 steps). It also fixed a wrong jump in `members/danilina/optimization/fast_pow.txt` (`JMZ 36` → `JMZ 35`).

**What we did with it:** accepted. **The decryption code was generated by the LLM** — declared in the Declaration of AI use.
**How we verified:** emulator (decryption C = 8, 26, 11 → Z = 2, 5, 11; T1–T8), then the real vnmsim (screenshots in `members/alan/screenshots/D_*` and the final tests).
**Verdict:** ✅ helpful
**Evidence:** `tests/README.md`

---

## Summary

- **Most helpful:** the fixed-line-range architecture with `build.py`, and the sign trick for comparison with only `JMZ`.
- **Worst / wrong:** `;` comments and the first guess about the instruction set — the LLM assumed a generic assembler instead of reading this simulator's manual.
- **vnmsim-specific things the LLM did not know at first:** comment syntax, exact instruction list, that comments and blank lines count in line numbers.
- **How we verified:** simulator manual, Python emulator, real vnmsim runs.
- **Rating as co-developer (1–5):** `<my rating + why>`
