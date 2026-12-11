# Self-Evaluation — Alans Arzumanjans (4601BDA)

My part: validation block (lines 40–54), encryption block (lines 55–84), repository and build setup, report sections.

---

## Originality — 5 / 5

**How unique was the problem?** Most vnmsim programs focus on simple calculations or conditions. We implemented a complete RSA cycle — key generation, encryption and decryption — using a machine with one register and ten instructions.

**Did the LLM lead to more creative solutions?** Yes. It suggested RSA, a Monte Carlo estimate of π and a tic-tac-toe referee. We chose RSA because it offered a good balance between originality and complexity.

**What makes the solution stand out?** The program encrypts and decrypts a message, then checks whether the original value is restored (`Z = X`). It also handles invalid input using error codes.

---

## Complexity — 4 / 5

**How challenging was it within vnmsim?** The simulator has no direct comparison or modulo instructions, labels, or built-in loops. I had to:
- Implement input checks using `ADD`, `DIV` and `JMZ`.
- Calculate remainders using `a − (a DIV N) · N`.
- Build a loop using a counter and absolute jump addresses.

I give 4 rather than 5 because my blocks were less complex than key generation, and we used naive exponentiation instead of square-and-multiply.

**Did the LLM let us tackle a more complex problem?** Yes. It helped us understand how RSA could be implemented using the available instructions.

**How did the collaboration improve my understanding of vnmsim?** I learned how easily absolute jump addresses can break when instructions are inserted or removed. This led us to use fixed line ranges and a build script.

---

## Solution Quality — 4 / 5

**Efficiency and effectiveness.** Both blocks passed their tests: validation with eight input values and encryption with eight test cases. The complete program also passed all eight final tests. Validation uses 10 instructions, encryption 21, and encryption with E = 3 takes 148 steps.

**How did LLM input improve the solution?** The LLM suggested reducing modulo N after each multiplication and using the sign trick for validation. It also helped identify a problem with testing individual blocks inside the complete program and suggested building them separately.

**What could be optimized further?**
- The sign trick only works within a limited input range (absolute value below 1000).
- Square-and-multiply could reduce the number of multiplications from E to approximately log₂(E).
- Removing unused padding lines could reduce execution steps, but jump addresses would need to be recalculated.

---

## LLM Co-development Skills — 4 / 5

**How effectively did I use the LLM?** I wrote my own validation and encryption blocks and used the LLM to review them, identify potential errors and suggest improvements. It also helped with planning, choosing the problem and organizing the team workflow.

**Did I keep critical thinking?** Yes. I checked suggestions against the simulator manual and tested them. For example, the LLM initially gave instructions for a different vnmsim version and suggested using `;` for comments, which was unsupported. I identified and corrected these issues.

**What strategies worked best?**
- Providing the exact simulator link and manual.
- Asking the LLM to review my code instead of generating it.
- Testing suggestions with specific inputs and expected results.
- Using the LLM to review architectural decisions.

**What would I do differently?** I would involve the LLM as a reviewer earlier and prepare more test cases from the beginning. I would also document important corrections and the reasons behind them more consistently.

---

## Next steps

- Implement square-and-multiply and compare execution steps.
- Learn how CPU comparison flags work compared with the `DIV`-based sign trick.
- Use the LLM mainly as a reviewer and debugging assistant in future projects.