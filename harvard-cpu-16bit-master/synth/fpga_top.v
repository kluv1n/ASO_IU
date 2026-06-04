// обёртка для синтеза на ПЛИС (добавить constraints.xdc)
module fpga_top (
    input  wire clk_100mhz,
    input  wire btn_reset,
    output wire led_halt
);

    wire rst = btn_reset;
    wire halted;

    cpu_top u_cpu (
        .clk   (clk_100mhz),
        .rst   (rst),
        .halted(halted)
    );

    assign led_halt = halted;

endmodule
