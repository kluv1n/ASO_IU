// управляющий автомат Moore (FSM)
// Регистр состояний + комбинационная логика переходов и выходов
module control_unit (
    input  wire        clk,
    input  wire        rst,
    input  wire [15:0] instr,
    input  wire        branch_taken,
    output reg         pc_en,
    output reg         pc_load,
    output reg         rf_we,
    output reg         rf_wsel,
    output reg         mem_we,
    output reg         mem_re,
    output reg  [2:0]  alu_op,
    output reg         halt
);

    // --- Коды операций ---
    localparam OP_ADD   = 4'h0;
    localparam OP_SUB   = 4'h1;
    localparam OP_AND   = 4'h2;
    localparam OP_OR    = 4'h3;
    localparam OP_XOR   = 4'h4;
    localparam OP_NOT   = 4'h5;
    localparam OP_LOAD  = 4'h6;
    localparam OP_STORE = 4'h7;
    localparam OP_JUMP  = 4'h8;
    localparam OP_BEQ   = 4'h9;
    localparam OP_HALT  = 4'hF;

    // --- Состояния FSM ---
    localparam ST_RESET      = 4'd0;
    localparam ST_FETCH      = 4'd1;
    localparam ST_DECODE     = 4'd2;
    localparam ST_EXEC_ALU   = 4'd3;
    localparam ST_EXEC_NOT   = 4'd4;
    localparam ST_EXEC_LOAD  = 4'd5;
    localparam ST_EXEC_STORE = 4'd6;
    localparam ST_MEM_READ   = 4'd7;
    localparam ST_MEM_WRITE  = 4'd8;
    localparam ST_EXEC_JUMP  = 4'd9;
    localparam ST_EXEC_BEQ   = 4'd10;
    localparam ST_WRITEBACK  = 4'd11;
    localparam ST_HALT       = 4'd12;

    reg [3:0] state, next_state;
    wire [3:0] opcode = instr[15:12];

    // Регистр состояний
    always @(posedge clk or posedge rst) begin
        if (rst)
            state <= ST_RESET;
        else
            state <= next_state;
    end

    // Логика переходов (комбинационная)
    always @(*) begin
        next_state = state;
        case (state)
            ST_RESET:      next_state = ST_FETCH;
            ST_FETCH:      next_state = ST_DECODE;
            ST_DECODE: begin
                case (opcode)
                    OP_ADD, OP_SUB, OP_AND, OP_OR, OP_XOR: next_state = ST_EXEC_ALU;
                    OP_NOT:   next_state = ST_EXEC_NOT;
                    OP_LOAD:  next_state = ST_EXEC_LOAD;
                    OP_STORE: next_state = ST_EXEC_STORE;
                    OP_JUMP:  next_state = ST_EXEC_JUMP;
                    OP_BEQ:   next_state = ST_EXEC_BEQ;
                    OP_HALT:  next_state = ST_HALT;
                    default:  next_state = ST_FETCH;
                endcase
            end
            ST_EXEC_ALU:   next_state = ST_WRITEBACK;
            ST_EXEC_NOT:   next_state = ST_WRITEBACK;
            ST_EXEC_LOAD:  next_state = ST_MEM_READ;
            ST_MEM_READ:   next_state = ST_WRITEBACK;
            ST_EXEC_STORE: next_state = ST_MEM_WRITE;
            ST_MEM_WRITE:  next_state = ST_FETCH;
            ST_EXEC_JUMP:  next_state = ST_FETCH;
            ST_EXEC_BEQ:   next_state = ST_FETCH;
            ST_WRITEBACK:  next_state = ST_FETCH;
            ST_HALT:       next_state = ST_HALT;
            default:       next_state = ST_RESET;
        endcase
    end

    // Логика выходов Moore — зависит только от state (и opcode в DECODE через state)
    always @(*) begin
        pc_en    = 1'b0;
        pc_load  = 1'b0;
        rf_we    = 1'b0;
        rf_wsel  = 1'b0;
        mem_we   = 1'b0;
        mem_re   = 1'b0;
        alu_op   = 3'b000;
        halt     = 1'b0;

        case (state)
            ST_FETCH: begin
                pc_en = 1'b1;
            end
            ST_EXEC_ALU: begin
                case (opcode)
                    OP_ADD: alu_op = 3'b000;
                    OP_SUB: alu_op = 3'b001;
                    OP_AND: alu_op = 3'b010;
                    OP_OR:  alu_op = 3'b011;
                    OP_XOR: alu_op = 3'b100;
                    default: alu_op = 3'b000;
                endcase
            end
            ST_EXEC_NOT: begin
                alu_op = 3'b101;
            end
            ST_EXEC_LOAD, ST_EXEC_STORE: begin
                alu_op = 3'b000; // адрес = rs1 + imm
            end
            ST_MEM_READ: begin
                mem_re = 1'b1;
            end
            ST_MEM_WRITE: begin
                mem_we = 1'b1;
            end
            ST_EXEC_JUMP: begin
                pc_load = 1'b1;
            end
            ST_EXEC_BEQ: begin
                if (branch_taken)
                    pc_load = 1'b1;
            end
            ST_WRITEBACK: begin
                rf_we = 1'b1;
                if (opcode == OP_LOAD)
                    rf_wsel = 1'b1;
                else if (opcode == OP_NOT)
                    alu_op = 3'b101;
                else if (opcode == OP_SUB)
                    alu_op = 3'b001;
                else if (opcode == OP_AND)
                    alu_op = 3'b010;
                else if (opcode == OP_OR)
                    alu_op = 3'b011;
                else if (opcode == OP_XOR)
                    alu_op = 3'b100;
                else
                    alu_op = 3'b000; // ADD и прочие R-тип
            end
            ST_HALT: begin
                halt = 1'b1;
            end
            default: ;
        endcase
    end

endmodule
