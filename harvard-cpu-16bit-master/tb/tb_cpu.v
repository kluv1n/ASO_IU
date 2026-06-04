// =============================================================================
// tb_cpu.v — тестовое окружение верификации
// =============================================================================
`timescale 1ns / 1ps

module tb_cpu;

    reg        clk = 0;
    reg        rst = 1;
    wire       halted;
    integer    cycles;
    integer    errors;
    integer    i;

    cpu_top uut (
        .clk   (clk),
        .rst   (rst),
        .halted(halted)
    );

    always #5 clk = ~clk;

    initial begin
        $dumpfile("sim/wave.vcd");
        $dumpvars(0, tb_cpu);

        errors = 0;
        cycles = 0;

        // Инициализация памяти данных для test_program
        uut.u_dmem.mem[10] = 16'd10;
        uut.u_dmem.mem[11] = 16'd3;
        uut.u_dmem.mem[12] = 16'h0000;

        // Сброс
        #20;
        rst = 0;
        $display("=== BMSTU-16 Simulation Start ===");

        // Ожидание HALT (макс. 5000 тактов)
        begin : wait_halt
            repeat (5000) begin
                @(posedge clk);
                cycles = cycles + 1;
                if (halted) begin
                    $display("CPU halted at cycle %0d", cycles);
                    disable wait_halt;
                end
            end
        end

        #20;
        check_results();

        if (errors == 0)
            $display("=== ALL TESTS PASSED (%0d cycles) ===", cycles);
        else
            $display("=== TESTS FAILED: %0d errors ===", errors);

        $finish;
    end

    task check_results;
        reg [15:0] r1, r2, r3, r4, r5, r6, r7;
        reg [15:0] mem12;
        begin
            r1 = uut.u_rf.regs[1];
            r2 = uut.u_rf.regs[2];
            r3 = uut.u_rf.regs[3];
            r4 = uut.u_rf.regs[4];
            r5 = uut.u_rf.regs[5];
            r6 = uut.u_rf.regs[6];
            r7 = uut.u_rf.regs[7];
            mem12 = uut.u_dmem.mem[12];

            $display("--- Register dump ---");
            $display("R1=%h R2=%h R3=%h R4=%h", r1, r2, r3, r4);
            $display("R5=%h R6=%h R7=%h MEM[12]=%h", r5, r6, r7, mem12);

            check_eq("R1", r1, 16'd10);
            check_eq("R2", r2, 16'd3);
            check_eq("R3", r3, 16'd13);
            check_eq("R4", r4, 16'd7);
            check_eq("R5", r5, 16'hFFF5);  // ~10
            check_eq("R6", r6, 16'd13);
            check_eq("R7", r7, 16'd9);
            check_eq("MEM[12]", mem12, 16'd13);
        end
    endtask

    task check_eq;
        input [8*32-1:0] name;
        input [15:0] actual, expected;
        begin
            if (actual !== expected) begin
                $display("FAIL %s: got %h, expected %h", name, actual, expected);
                errors = errors + 1;
            end else
                $display("PASS %s = %h", name, actual);
        end
    endtask

endmodule
