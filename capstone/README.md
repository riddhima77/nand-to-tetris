# Capstone Project - K = 50

- K mod 3 = 2 -> extra feature: warning for duplicate labels
- K mod 4 = 2 -> box width = 16 x 3 = 48 pixels (3 words)
- Box: rows 50-69 (20 rows), start address 16384 + 32*50 = 17984

## Part A
Copy CPU.hdl, Memory.hdl, Computer.hdl into nand2tetris/projects/05/
and run CPU.tst, Memory.tst, ComputerAdd.tst, ComputerMax.tst, ComputerRect.tst
in the Hardware Simulator. Built-in ARegister and DRegister are used.

## Part B
    python assembler.py tests/Add.asm
    python assembler.py tests/DupTest.asm   (shows duplicate-label warning)

## Part C
    python assembler.py Box.asm     -> Box.hack (60 instructions)
Load Box.hack in the CPU Emulator, run, and hold any key.
