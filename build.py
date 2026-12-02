#!/usr/bin/env python3
"""Assemble blocks/*.txt into the final vnmsim program.

Each block lives in a fixed line range (see README.md, "Как устроен код").
Unused lines are left blank — vnmsim treats them as NOP — so absolute
jump targets never shift when blocks are combined.

Usage:
  python build.py              all blocks     -> build/P1_EX6_<TEAM>.txt
  python build.py encrypt      only one block -> build/P1_EX6_<TEAM>.txt
                               (keygen | validate | encrypt | decrypt)
  python build.py --release    all blocks     -> P1_EX6_<TEAM>.txt (for submission)

Exit code 1 on any error (block too long, bad jump target, unknown opcode...).
"""
import sys
from pathlib import Path

TEAM = "SAD"
BLOCKS = Path("blocks")

HEADER = [
    "// RSA on vnmsim: keygen -> validate -> encrypt -> decrypt",
    "// IN:  P, Q (primes), E (public exponent), X (message)",
    "// OUT: N, F, D (keys), C (ciphertext), Z (= X on success)",
    "// Z = -1: X out of range 0..N-1   Z = -2: no D exists for this E",
    "// Team: " + TEAM,
]

# (first_line, last_line, source) — source is a block name or fixed lines
LAYOUT = [
    (0, 4, HEADER),
    (5, 39, "keygen"),
    (40, 54, "validate"),
    (55, 84, "encrypt"),
    (85, 114, "decrypt"),
    (115, 115, ["HLT // success: Z == X"]),
    (116, 118, ["LOD #-1 // error: X out of range", "STO Z", "HLT"]),
    (119, 121, ["LOD #-2 // error: no private key D", "STO Z", "HLT"]),
]
FILES = {"keygen": "K_keygen.txt", "validate": "V_validate.txt",
         "encrypt": "E_encrypt.txt", "decrypt": "D_decrypt.txt"}

OPCODES = {"LOD", "STO", "ADD", "SUB", "MUL", "DIV", "JMZ", "JMP", "NOP", "HLT"}


def code_part(line: str) -> str:
    return line.split("//", 1)[0].strip()


def main(args: list[str]) -> int:
    release = "--release" in args
    only = [a for a in args if not a.startswith("--")]
    if only and (release or len(only) > 1 or only[0] not in FILES):
        print("usage: python build.py [keygen|validate|encrypt|decrypt] | --release")
        return 1

    errors: list[str] = []
    program: list[str] = []
    block_starts = set()

    for first, last, source in LAYOUT:
        size = last - first + 1
        if isinstance(source, str):
            block_starts.add(first)
            name = FILES[source]
            if only and source != only[0]:
                lines = []
                name += " (skipped)"
            else:
                lines = (BLOCKS / FILES[source]).read_text(encoding="utf-8").rstrip().splitlines()
        else:
            lines, name = source, f"fixed {first}-{last}"
        if len(lines) > size:
            errors.append(f"{name}: {len(lines)} lines, range {first}-{last} allows {size}")
            lines = lines[:size]
        print(f"  {first:>3}-{last:<3} {name:<26} {len(lines):>2}/{size} lines")
        program += lines + [""] * (size - len(lines))

    last_line = len(program) - 1
    for n, line in enumerate(program):
        code = code_part(line)
        if not code or code.lstrip("-").isdigit():
            continue
        parts = code.split()
        op = parts[0].upper()
        arg = parts[1] if len(parts) > 1 else None
        if op not in OPCODES:
            errors.append(f"line {n}: unknown instruction '{parts[0]}'")
        elif op == "STO" and arg and arg.startswith("#"):
            errors.append(f"line {n}: STO with immediate is not allowed")
        elif op in ("JMP", "JMZ"):
            if not (arg and arg.isdigit()):
                errors.append(f"line {n}: {op} needs a line number (no labels)")
            elif int(arg) > last_line:
                errors.append(f"line {n}: {op} {arg} is past the end ({last_line})")
            elif not code_part(program[int(arg)]) and int(arg) not in block_starts:
                print(f"  warning: line {n}: {op} {arg} targets an empty line")

    if errors:
        print("\nBUILD FAILED:")
        for e in errors:
            print("  - " + e)
        return 1

    out = Path(f"P1_EX6_{TEAM}.txt") if release else Path("build") / f"P1_EX6_{TEAM}.txt"
    out.parent.mkdir(exist_ok=True)
    out.write_text("\n".join(program) + "\n", encoding="utf-8")
    print(f"\nOK -> {out} ({len(program)} lines)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
