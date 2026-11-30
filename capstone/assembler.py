#!/usr/bin/env python3
"""
Hack Assembler - Capstone Project
K = 50  ->  K mod 3 = 2
Extra feature: WARNING if the same label is written twice.
Usage: python assembler.py Prog.asm
"""
import sys
import os

COMP = {
    "0":   "0101010", "1":   "0111111", "-1":  "0111010",
    "D":   "0001100", "A":   "0110000", "!D":  "0001101",
    "!A":  "0110001", "-D":  "0001111", "-A":  "0110011",
    "D+1": "0011111", "A+1": "0110111", "D-1": "0001110",
    "A-1": "0110010", "D+A": "0000010", "D-A": "0010011",
    "A-D": "0000111", "D&A": "0000000", "D|A": "0010101",
    "M":   "1110000", "!M":  "1110001", "-M":  "1110011",
    "M+1": "1110111", "M-1": "1110010", "D+M": "1000010",
    "D-M": "1010011", "M-D": "1000111", "D&M": "1000000",
    "D|M": "1010101",
    "A+D": "0000010", "M+D": "1000010", "A&D": "0000000",
    "M&D": "1000000", "A|D": "0010101", "M|D": "1010101",
}

JUMP = {
    "":    "000", "JGT": "001", "JEQ": "010", "JGE": "011",
    "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111",
}

PREDEFINED = {
    "SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
    "SCREEN": 16384, "KBD": 24576,
}
for i in range(16):
    PREDEFINED["R" + str(i)] = i


def clean(line):
    """Remove the comment and all spaces."""
    line = line.split("//")[0]
    return "".join(line.split())


def translate_c(text, line_no):
    """Turn a C-instruction like D=D+M;JGT into 16 bits."""
    dest, jump = "", ""
    if "=" in text:
        dest, text = text.split("=", 1)
    if ";" in text:
        text, jump = text.split(";", 1)
    comp = text

    if comp not in COMP or jump not in JUMP or any(c not in "AMD" for c in dest):
        raise SyntaxError("Line " + str(line_no) + ": invalid instruction")

    d = ("1" if "A" in dest else "0") + \
        ("1" if "D" in dest else "0") + \
        ("1" if "M" in dest else "0")
    return "111" + COMP[comp] + d + JUMP[jump]


def first_pass(lines):
    symbols = dict(PREDEFINED)
    label_first_line = {}
    instructions = []

    for line_no, raw in enumerate(lines, start=1):
        text = clean(raw)
        if not text:
            continue                        # skip blank/comment lines

        if text.startswith("(") and text.endswith(")"):
            label = text[1:-1]

            # ===== EXTRA FEATURE (K mod 3 = 2) =====
            if label in label_first_line:
                print("WARNING: Line " + str(line_no) + ": label '" + label +
                      "' is written twice (first written on line " +
                      str(label_first_line[label]) + "). Keeping the first address (" +
                      str(symbols[label]) + ").")
                continue
            # =======================================

            label_first_line[label] = line_no
            symbols[label] = len(instructions)
        else:
            instructions.append((line_no, text))

    return symbols, instructions


def second_pass(symbols, instructions):
    output = []
    next_var = 16

    for line_no, text in instructions:
        if text.startswith("@"):
            value = text[1:]
            if value.isdigit():
                address = int(value)
            else:
                if value not in symbols:     # new variable
                    symbols[value] = next_var
                    next_var += 1
                address = symbols[value]
            output.append(format(address, "016b"))
        else:
            output.append(translate_c(text, line_no))

    return output


def main():
    if len(sys.argv) != 2 or not sys.argv[1].endswith(".asm"):
        print("Usage: python assembler.py Prog.asm")
        sys.exit(1)

    asm_file = sys.argv[1]
    hack_file = os.path.splitext(asm_file)[0] + ".hack"

    with open(asm_file) as f:
        lines = f.readlines()

    symbols, instructions = first_pass(lines)
    binary = second_pass(symbols, instructions)

    with open(hack_file, "w") as f:
        f.write("\n".join(binary) + "\n")

    print("Done: " + asm_file + " -> " + hack_file +
          " (" + str(len(binary)) + " instructions)")


if __name__ == "__main__":
    main()
