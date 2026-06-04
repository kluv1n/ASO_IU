// 8 регистров по 16 бит, R0 жёстко привязан к нулю

module register_file (
    input  wire        clk,
    input  wire        we,
    input  wire [2:0]  waddr,
    input  wire [15:0] wdata,
    input  wire [2:0]  raddr1,
    input  wire [2:0]  raddr2,
    output wire [15:0] rdata1,
    output wire [15:0] rdata2
);

    reg [15:0] regs [1:7];

    integer i;

    always @(posedge clk) begin
        if (we && (waddr != 3'b000))
            regs[waddr] <= wdata;
    end

    assign rdata1 = (raddr1 == 3'b000) ? 16'h0000 : regs[raddr1];
    assign rdata2 = (raddr2 == 3'b000) ? 16'h0000 : regs[raddr2];

endmodule
