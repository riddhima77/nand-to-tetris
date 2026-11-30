// Step 3: 20 rows x 3 words, using loops (always black)
    @17984
    D=A
    @addr
    M=D             // addr = start of row 50
    @20
    D=A
    @rows
    M=D             // rows = 20

(ROWLOOP)
    @addr
    D=M
    @ptr
    M=D             // ptr = start of this row
    @3
    D=A
    @cols
    M=D             // cols = 3 words

(COLLOOP)
    @ptr
    A=M
    M=-1            // paint 16 pixels
    @ptr
    M=M+1           // move right
    @cols
    MD=M-1
    @COLLOOP
    D;JGT

    @32
    D=A
    @addr
    M=D+M           // next row = +32 words
    @rows
    MD=M-1
    @ROWLOOP
    D;JGT

(END)
    @END
    0;JMP
