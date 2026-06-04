// верхний уровень ядра (Гарвардская архитектура)

module cpu_top (
    input  wire clk,
    input  wire rst,
    output wire halted
);

    // --- Поля команды ---
    wire [3:0]  opcode = ir[15:12];
    wire [2:0]  rd     = ir[11:9];
    wire [2:0]  rs1    = ir[8:6];
  // R-тип: rs2 в [5:3]; STORE/BEQ: rs2 в [11:9] (поле rd)
    wire [2:0]  rs2    = (opcode == 4'h7 || opcode == 4'h9) ? ir[11:9] : ir[5:3];
    wire [5:0]  imm6   = ir[5:0];

    // --- Внутренние сигналы ---
    reg  [15:0] ir;
    wire [15:0] pc;
    wire [15:0] instr_mem;
    wire [15:0] rs1_data, rs2_data;
    wire [15:0] alu_y;
    wire [15:0] mem_rdata;
    wire [15:0] rf_wdata;
    wire [7:0]  mem_addr;
    wire        branch_taken;
    wire [15:0] branch_target;
    wire [15:0] jump_addr;
    wire [15:0] pc_in;

    // Управление
    wire pc_en, pc_load, rf_we, rf_wsel, mem_we, mem_re, halt;
    wire [2:0] alu_op;

    // Знаковое расширение imm6
    wire [15:0] imm_ext = {{10{imm6[5]}}, imm6};

    assign branch_taken  = (rs1_data == rs2_data);
    assign branch_target = pc + imm_ext;
    assign jump_addr     = {4'b0000, ir[11:0]};
    assign pc_in         = (opcode == 4'h8) ? jump_addr : branch_target;
    assign mem_addr      = alu_y[7:0];
    assign rf_wdata      = rf_wsel ? mem_rdata : alu_y;

    // Program Counter
    program_counter u_pc (
        .clk   (clk),
        .rst   (rst),
        .en    (pc_en),
        .load  (pc_load),
        .din   (pc_in),
        .q     (pc)
    );

    // Instruction Memory
    instruction_memory u_imem (
        .addr  (pc[7:0]),
        .data  (instr_mem)
    );

    // Захват команды на этапе FETCH
    always @(posedge clk or posedge rst) begin
        if (rst)
            ir <= 16'h0000;
        else if (pc_en)
            ir <= instr_mem;
    end

    // Register File
    register_file u_rf (
        .clk    (clk),
        .we     (rf_we),
        .waddr  (rd),
        .wdata  (rf_wdata),
        .raddr1 (rs1),
        .raddr2 (rs2),
        .rdata1 (rs1_data),
        .rdata2 (rs2_data)
    );

    assign halted = halt;

    // ALU
    alu u_alu (
        .a   (rs1_data),
        .b   ((opcode == 4'h5) ? 16'h0000 :
              ((opcode == 4'h6) || (opcode == 4'h7)) ? imm_ext : rs2_data),
        .op  (alu_op),
        .y   (alu_y)
    );

    // Data Memory
    data_memory u_dmem (
        .clk   (clk),
        .we    (mem_we),
        .addr  (mem_addr),
        .wdata (rs2_data),
        .rdata (mem_rdata)
    );

    // Control Unit (FSM Moore)
    control_unit u_cu (
        .clk           (clk),
        .rst           (rst),
        .instr         (ir),
        .branch_taken  (branch_taken),
        .pc_en         (pc_en),
        .pc_load       (pc_load),
        .rf_we         (rf_we),
        .rf_wsel       (rf_wsel),
        .mem_we        (mem_we),
        .mem_re        (mem_re),
        .alu_op        (alu_op),
        .halt          (halt)
    );

endmodule
