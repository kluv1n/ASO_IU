// счётчик команд
module program_counter (
    input  wire        clk,
    input  wire        rst,
    input  wire        en,
    input  wire        load,
    input  wire [15:0] din,
    output reg  [15:0] q
);

    always @(posedge clk or posedge rst) begin
        if (rst)
            q <= 16'h0000;
        else if (load)
            q <= din;
        else if (en)
            q <= q + 16'd1;
    end

endmodule
