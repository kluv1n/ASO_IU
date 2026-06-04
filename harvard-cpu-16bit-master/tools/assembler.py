#!/usr/bin/env python3
"""
Ассемблер для ядра BMSTU-16.
Использование:
    python assembler.py programs/test_program.asm -o programs/test_program.hex
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

OPCODES = {
    "ADD": 0x0, "SUB": 0x1, "AND": 0x2, "OR": 0x3, "XOR": 0x4,
    "NOT": 0x5, "LOAD": 0x6, "STORE": 0x7, "JUMP": 0x8, "BEQ": 0x9,
    "HALT": 0xF,
}


def parse_reg(token: str) -> int:
    token = token.strip().upper()
    if token.startswith("R"):
        n = int(token[1:])
        if 0 <= n <= 7:
            return n
    raise ValueError(f"Неверный регистр: {token}")


def parse_imm(token: str) -> int:
    token = token.strip()
    if token.startswith("#"):
        token = token[1:]
    if token.startswith("0X"):
        val = int(token, 16)
    else:
        val = int(token, 0)
    if not (-32 <= val <= 63):
        raise ValueError(f"imm6 вне диапазона: {val}")
    return val & 0x3F


def encode_r(op: int, rd: int, rs1: int, rs2: int) -> int:
    return (op << 12) | (rd << 9) | (rs1 << 6) | (rs2 << 3)


def encode_i(op: int, rd: int, rs1: int, imm6: int) -> int:
    return (op << 12) | (rd << 9) | (rs1 << 6) | (imm6 & 0x3F)


def encode_store(op: int, rs2: int, rs1: int, imm6: int) -> int:
    return (op << 12) | (rs2 << 9) | (rs1 << 6) | (imm6 & 0x3F)


def encode_jump(op: int, addr: int) -> int:
    return (op << 12) | (addr & 0xFFF)


def encode_beq(op: int, rs1: int, rs2: int, imm6: int) -> int:
    return (op << 12) | (rs2 << 9) | (rs1 << 6) | (imm6 & 0x3F)


def assemble_line(line: str, labels: dict[str, int], addr: int) -> int | None:
    line = line.split(";")[0].strip()
    if not line or line.startswith("#"):
        return None

    if ":" in line and line.endswith(":"):
        return None

    parts = [p.strip() for p in line.replace(",", " ").split()]
    mnem = parts[0].upper()

    if mnem == "ADD" or mnem == "SUB" or mnem == "AND" or mnem == "OR" or mnem == "XOR":
        rd, rs1, rs2 = map(parse_reg, parts[1:4])
        return encode_r(OPCODES[mnem], rd, rs1, rs2)

    if mnem == "NOT":
        rd, rs1 = map(parse_reg, parts[1:3])
        return encode_i(OPCODES[mnem], rd, rs1, 0)

    if mnem == "LOAD":
        rd, rs1 = map(parse_reg, parts[1:3])
        imm = parse_imm(parts[3])
        return encode_i(OPCODES[mnem], rd, rs1, imm)

    if mnem == "STORE":
        rs2, rs1 = map(parse_reg, parts[1:3])
        imm = parse_imm(parts[3])
        return encode_store(OPCODES[mnem], rs2, rs1, imm)

    if mnem == "JUMP":
        target = parts[1]
        if target.upper().startswith("R"):
            raise ValueError("JUMP принимает метку или адрес, не регистр")
        if target in labels:
            addr_val = labels[target]
        else:
            addr_val = int(target, 0)
        return encode_jump(OPCODES[mnem], addr_val)

    if mnem == "BEQ":
        rs1, rs2 = map(parse_reg, parts[1:3])
        imm_tok = parts[3]
        if imm_tok in labels:
            offset = labels[imm_tok] - (addr + 1)
        else:
            offset = parse_imm(imm_tok)
        return encode_beq(OPCODES[mnem], rs1, rs2, offset & 0x3F)

    if mnem == "HALT":
        return OPCODES["HALT"] << 12

    raise ValueError(f"Неизвестная команда: {mnem}")


def collect_labels(lines: list[str]) -> dict[str, int]:
    labels: dict[str, int] = {}
    addr = 0
    for line in lines:
        raw = line.split(";")[0].strip()
        if not raw:
            continue
        if raw.endswith(":"):
            label = raw[:-1].strip()
            labels[label] = addr
            continue
        parts = raw.replace(",", " ").split()
        if parts[0].upper() in OPCODES or parts[0].endswith(":"):
            if not raw.endswith(":"):
                addr += 1
    return labels


def assemble(source: Path) -> list[int]:
    text = source.read_text(encoding="utf-8").splitlines()
    labels = collect_labels(text)
    program: list[int] = []
    addr = 0
    for line in text:
        if line.strip().endswith(":"):
            continue
        word = assemble_line(line, labels, addr)
        if word is not None:
            program.append(word)
            addr += 1
    return program


def main() -> int:
    parser = argparse.ArgumentParser(description="Ассемблер BMSTU-16")
    parser.add_argument("input", type=Path)
    parser.add_argument("-o", "--output", type=Path, required=True)
    args = parser.parse_args()

    program = assemble(args.input)
    lines = [f"{w:04X}" for w in program]
    while len(lines) < 256:
        lines.append("0000")
    args.output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Собрано {len(program)} команд -> {args.output}")
    for i, w in enumerate(program):
        print(f"  [{i:02d}] 0x{w:04X}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
