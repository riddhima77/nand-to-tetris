# make_tests.py - creates Add.asm, Max.asm, Rect.asm inside tests folder
import os

os.makedirs("tests", exist_ok=True)

files = {}

files["Add.asm"] = """// Computes R0 = 2 + 3
@2
D=A
@3
D=D+A
@0
M=D
"""

files["Max.asm"] = """// Computes R2 = max(R0, R1)
   @R0
   D=M
   @R1
   D=D-M
   @OUTPUT_FIRST
   D;JGT
   @R1
   D=M
   @OUTPUT_D
   0;JMP
(OUTPUT_FIRST)
   @R0
   D=M
(OUTPUT_D)
   @R2
   M=D
(INFINITE_LOOP)
   @INFINITE_LOOP
   0;JMP
"""

files["Rect.asm"] = """// Draws a rectangle 16 pixels wide and R0 pixels high
   @0
   D=M
   @INFINITE_LOOP
   D;JLE
   @counter
   M=D
   @SCREEN
   D=A
   @address
   M=D
(LOOP)
   @address
   A=M
   M=-1
   @address
   D=M
   @32
   D=D+A
   @address
   M=D
   @counter
   MD=M-1
   @LOOP
   D;JGT
(INFINITE_LOOP)
   @INFINITE_LOOP
   0;JMP
"""

for name, code in files.items():
    with open(os.path.join("tests", name), "w") as f:
        f.write(code)
    print("Created: tests/" + name)