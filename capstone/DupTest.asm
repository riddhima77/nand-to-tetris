// DupTest.asm - tests duplicate-label warning (K mod 3 = 2)
(LOOP)
    @LOOP
    0;JMP
(LOOP)
    @LOOP
    0;JMP
