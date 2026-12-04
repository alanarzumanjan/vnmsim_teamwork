# Self-Evaluation — Alans Arzumanjans (4601BDA)

*Draft — edit before putting it into the CW1 document (Exercise 6 → Self-Evaluation).*

My part: validation block (lines 40–54), encryption block (lines 55–84), repository and build setup, report sections.

---

## Originality — 5 / 5

**How unique was the problem?** Most vnmsim programs are sums, sorting or simple conditions. We implemented the full RSA cycle — key generation, encryption and decryption — on a machine with one register and ten instructions. RSA is a real algorithm used in HTTPS, so the result is not a toy exercise, but it still fits the simulator because every multiplication is reduced modulo N and all numbers stay small.

**Did the LLM lead to more creative solutions?** Yes. My first ideas were close to the usual exercises (number digits, coin change). When I asked the LLM for "something really original", it proposed RSA, a Monte Carlo estimate of π and a tic-tac-toe referee. We chose RSA ourselves because it had the best balance between originality and the risk of not finishing.

**What makes the solution stand out?** It is a complete, verifiable cycle: the program decrypts its own ciphertext and checks Z = X. It also handles invalid input with error codes (−1, −2) instead of producing wrong results silently.

---

## Complexity — 4 / 5

**How challenging was it within vnmsim?** The simulator has no comparison instruction, no modulo, no loops and no subroutines. In my blocks I had to:
- build "X < 0" and "X ≥ N" checks from `ADD`, `DIV` and `JMZ` only (the sign trick `(d + 1000) DIV 1000`);
- build modular exponentiation from a counter loop and compute the remainder as `a − (a DIV N)·N`;
- keep track of absolute line numbers for every jump, because vnmsim has no labels.

I give 4 and not 5 because my blocks are the simpler half of the program: the key-generation search is harder, and we used naive exponentiation instead of square-and-multiply.

**Did the LLM let us tackle a more complex problem?** Yes. Without it we would probably not have chosen RSA, because we would not have been sure it could be built from these instructions. The LLM showed quickly that every RSA step maps to a few vnmsim operations.

**How did the collaboration improve my understanding of vnmsim?** It made me understand why absolute jumps are a real engineering problem: inserting one comment line shifts every jump after it. This is why we designed fixed line ranges per block and a build script.

---

## Solution Quality — 4 / 5

**Efficiency and effectiveness.** Both blocks pass all tests: validation for X = −999, −1, 0, 1, 32, 33, 500, 999 and encryption for 8 cases compared with the expected `X^E mod N`. The whole program passes all 8 final tests. The validation block uses 10 lines and encryption 21; one encryption with E = 3 takes 148 steps. Reducing modulo N after every multiplication keeps all values below N², so there is no risk of very large numbers.

**How did LLM input improve the solution?** The modulo-after-every-step idea and the sign trick came from the LLM. It also found a design bug in our own team workflow — testing one block on the full program caused an infinite loop once the key-generation block existed — and suggested building one block at a time.

**What could be optimized further?**
- The sign trick only works for numbers with absolute value below 1000 (X = −2500 would not be caught). This is documented as an input limit, but a general solution would be better.
- Naive exponentiation needs E multiplications; square-and-multiply would need about log₂(E). For D = 27 this matters.
- The blank padding lines between blocks also cost steps; after the program is final, they could be removed and the jumps recalculated.

---

## LLM Co-development Skills — 3 / 5

**How effectively did I use the LLM?** Very effectively for planning, choosing the problem and designing the team workflow. But for my own blocks I relied on it too much: **the code of the validation and encryption blocks was written by the LLM**, and I only reviewed and tested it. The assignment says the LLM should be an advisor, not the programmer, so I do not give myself more than 3.

**Did I keep critical thinking?** Partly. I did not accept answers without checking: the LLM's first answer about the instruction set was for a different version of vnmsim, and its plan used `;` comments, which vnmsim does not support — both were caught by checking the simulator's manual. Every block was tested on the real simulator before I accepted it.

**What strategies worked best?**
- Giving the LLM the exact simulator (link and manual), not just "vnmsim" — generic knowledge was wrong.
- Asking it to verify its own work (it found two bugs in its own design that way).
- Testing every suggestion with concrete inputs and expected outputs before accepting it.

**What I would do differently:** write the code myself first and use the LLM for review and debugging, not for generation. I would learn more from my own mistakes in the jump numbering than from reading correct code.

---

## Next steps

- Rewrite the encryption loop myself with square-and-multiply and compare the number of steps.
- Learn how real CPUs implement comparison (status flags) compared with our `DIV`-based sign trick.
- In the next project, use the LLM mainly as a reviewer from the start.
