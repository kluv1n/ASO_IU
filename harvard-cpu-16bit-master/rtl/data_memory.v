// data_memory.v — память данных (256 x 16)
module data_memory (
    input  wire        clk,
    input  wire        we,
    input  wire [7:0]  addr,
    input  wire [15:0] wdata,
    output wire [15:0] rdata
);

    reg [15:0] mem [0:255];

    integer i;

    initial begin
        for (i = 0; i < 256; i = i + 1)
            mem[i] = 16'h0000;
    end

    assign rdata = mem[addr];

    always @(posedge clk) begin
        if (we)
            mem[addr] <= wdata;
    end

endmodule
