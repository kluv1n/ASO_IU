// память команд (256 x 16), инициализация из файла
module instruction_memory (
    input  wire [7:0]  addr,
    output wire [15:0] data
);

    reg [15:0] mem [0:255];

    initial begin
        $readmemh("test_program.hex", mem);
    end

    assign data = mem[addr];

endmodule
