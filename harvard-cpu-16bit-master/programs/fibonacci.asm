; fibonacci.asm — F(8)=21, результат в MEM[3]
; MEM[0]=0, MEM[1]=1, MEM[2]=7 (число итераций для F(8)=21), MEM[4]=1

    LOAD R1, R0, #0
    LOAD R2, R0, #1
    LOAD R3, R0, #2
    LOAD R4, R0, #4
loop:
    ADD  R5, R1, R2
    ADD  R1, R2, R0
    ADD  R2, R5, R0
    SUB  R3, R3, R4
    BEQ  R3, R0, end
    JUMP loop
end:
    STORE R2, R0, #3
    HALT
