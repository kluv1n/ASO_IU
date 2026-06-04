// tb_fib.v — проверка программы Fibonacci
`timescale 1ns / 1ps

module tb_fib;

    reg        clk = 0;
    reg        rst = 1;
    wire       halted;
    integer    cycles;
    integer    errors;

    cpu_top uut (
        .clk   (clk),
        .rst   (rst),
        .halted(halted)
    );

    always #5 clk = ~clk;

    initial begin
        $dumpfile("sim/wave_fib.vcd");
        $dumpvars(0, tb_fib);

        errors = 0;
        cycles = 0;

        uut.u_dmem.mem[0]  = 16'd0;
        uut.u_dmem.mem[1]  = 16'd1;
        uut.u_dmem.mem[2]  = 16'd7;  // 7 итераций -> F(8)=21
        uut.u_dmem.mem[4]  = 16'd1;

        #20;
        rst = 0;
        $display("=== Fibonacci test start ===");

        begin : wait_loop
            repeat (8000) begin
                @(posedge clk);
                cycles = cycles + 1;
                if (halted) disable wait_loop;
            end
        end

        #20;
        if (uut.u_dmem.mem[3] !== 16'd21) begin
            $display("FAIL MEM[3]: got %0d, expected 21", uut.u_dmem.mem[3]);
            errors = errors + 1;
        end else
            $display("PASS MEM[3] = 21 (F8)");

        if (uut.u_rf.regs[2] !== 16'd21) begin
            $display("FAIL R2: got %0d, expected 21", uut.u_rf.regs[2]);
            errors = errors + 1;
        end else
            $display("PASS R2 = 21");

        if (errors == 0)
            $display("=== FIBONACCI PASSED (%0d cycles) ===", cycles);
        else
            $display("=== FIBONACCI FAILED ===");

        $finish;
    end

endmodule
