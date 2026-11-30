// ============================================================
// Box.asm  -  Capstone Project, K = 50
// Key pressed  -> black box.   Key released -> box cleared.
// Box: row 50, 20 rows tall, 48 px (3 words) wide
// Start address = 16384 + 32*50 = 17984
// VIVA: move box -> change @50 | height -> @20 | width -> @3
// ============================================================

(MAIN)
    @KBD
    D=M
    @PRESSED
    D;JNE           // key pressed -> go to PRESSED
    @color
    M=0             // no key -> white
    @DRAW
    0;JMP
(PRESSED)
    @color
    M=-1            // key -> black

(DRAW)
    // addr = SCREEN + 32*ROW  (double 5 times = x32)
    @50             // ROW = K
    D=A
    @tmp
    M=D
    D=D+M           // x2
    M=D
    D=D+M           // x4
    M=D
    D=D+M           // x8
    M=D
    D=D+M           // x16
    M=D
    D=D+M           // x32  -> 1600
    @SCREEN
    D=D+A           // 17984
    @addr
    M=D

    @20             // HEIGHT
    D=A
    @rows
    M=D

(ROWLOOP)
    @addr
    D=M
    @ptr
    M=D
    @3              // WIDTH in words
    D=A
    @cols
    M=D

(COLLOOP)
    @color
    D=M
    @ptr
    A=M
    M=D             // paint with current color
    @ptr
    M=M+1
    @cols
    MD=M-1
    @COLLOOP
    D;JGT

    @32
    D=A
    @addr
    M=D+M
    @rows
    MD=M-1
    @ROWLOOP
    D;JGT

    @MAIN
    0;JMP           // check keyboard again, forever
