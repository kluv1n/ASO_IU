# Архитектура процессора BMSTU-16

## Структурная схема (блоки)

```mermaid
flowchart TB
    subgraph CU["Control Unit (FSM Moore)"]
        SR["Регистр состояний"]
        NS["Логика переходов"]
        OL["Логика выходов"]
        SR --> NS --> SR
        SR --> OL
    end

    subgraph DP["Data Path"]
        PC["Program Counter"]
        IM["Instruction Memory"]
        RF["Register File 8x16"]
        ALU["ALU"]
        DM["Data Memory 256x16"]
    end

    CLK((clk)) --> CU
    CLK --> DP
    RST((rst)) --> CU
    RST --> DP

    PC -->|addr| IM
    IM -->|instr| CU
    CU -->|pc_load pc_inc| PC
    CU -->|rf_we rf_addr| RF
    RF -->|rs1 rs2| ALU
    RF -->|rs1 rs2| DM
    ALU -->|result| RF
    ALU -->|result| DM
    CU -->|alu_op mem_we| ALU
    CU -->|addr we| DM
    DM -->|rdata| RF
```

## Диаграмма состояний FSM (Moore)

```mermaid
stateDiagram-v2
    [*] --> S_RESET
    S_RESET --> S_FETCH : rst отпущен
    S_FETCH --> S_DECODE
    S_DECODE --> S_EXEC_ALU : ADD SUB AND OR XOR
    S_DECODE --> S_EXEC_NOT : NOT
    S_DECODE --> S_EXEC_LOAD : LOAD
    S_DECODE --> S_EXEC_STORE : STORE
    S_DECODE --> S_EXEC_JUMP : JUMP
    S_DECODE --> S_EXEC_BEQ : BEQ
    S_DECODE --> S_HALT : HALT
    S_EXEC_ALU --> S_WRITEBACK
    S_EXEC_NOT --> S_WRITEBACK
    S_EXEC_LOAD --> S_MEM_READ
    S_MEM_READ --> S_WRITEBACK
    S_EXEC_STORE --> S_MEM_WRITE
    S_EXEC_JUMP --> S_FETCH
    S_EXEC_BEQ --> S_FETCH : rs1!=rs2
    S_EXEC_BEQ --> S_FETCH : rs1==rs2, PC обновлён
    S_WRITEBACK --> S_FETCH
    S_MEM_WRITE --> S_FETCH
    S_HALT --> S_HALT
```

## Сигналы управления (выходы FSM)

| Сигнал | Назначение |
|--------|------------|
| `pc_inc` | Инкремент PC на этапе FETCH |
| `pc_load` | Загрузка PC (JUMP/BEQ) |
| `pc_src` | Источник: 0=jump_addr, 1=alu_result |
| `rf_we` | Разрешение записи в RF |
| `rf_wsel` | Источник записи: 0=ALU, 1=memory |
| `mem_we` | Запись в память данных |
| `mem_re` | Чтение памяти данных |
| `alu_op` | Код операции АЛУ |
| `halt` | Процессор остановлен |

## Модули RTL

| Файл | Назначение |
|------|------------|
| `rtl/alu.v` | Арифметико-логическое устройство |
| `rtl/register_file.v` | Регистровый файл |
| `rtl/control_unit.v` | Управляющий автомат (FSM) |
| `rtl/program_counter.v` | Счётчик команд |
| `rtl/instruction_memory.v` | Память команд |
| `rtl/data_memory.v` | Память данных |
| `rtl/cpu_top.v` | Верхний уровень |
