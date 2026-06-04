; test_program.asm — проверка базового набора команд
; Память данных (инициализируется в testbench):
;   addr 10 = 10, addr 11 = 3

start:
    LOAD R1, R0, #10      ; R1 = 10
    LOAD R2, R0, #11      ; R2 = 3
    ADD  R3, R1, R2       ; R3 = 13
    SUB  R4, R1, R2       ; R4 = 7
    AND  R5, R1, R2       ; R5 = 2
    OR   R6, R1, R2       ; R6 = 11
    XOR  R7, R1, R2       ; R7 = 9
    NOT  R5, R1, R0       ; R5 = ~10 = 0xFFF5
    STORE R3, R0, #12     ; MEM[12] = 13
    LOAD R6, R0, #12      ; R6 = 13
    BEQ  R3, R6, ok       ; ветвление: равны -> переход
    ADD  R7, R0, R0       ; не должно выполниться
ok:
    JUMP done
skip:
    ADD  R1, R0, R0
done:
    HALT
