# Чеклист сдачи курсовой

## Уже готово в папке `processor/`

- [x] ISA (`docs/ISA_Manual.md`)
- [x] Verilog: ALU, Register_File, Control_Unit (FSM Moore), cpu_top
- [x] Testbench + тестовая программа
- [x] Python-ассемблер
- [x] Программа Fibonacci
- [x] Диаграммы архитектуры и FSM (`docs/ARCHITECTURE.md`)
- [x] Инструкции по синтезу (`synth/README_SYNTH.md`)

## Нужно сделать вам

### 1. Симуляция (обязательно)

```powershell
cd processor
# Установка (один раз, PowerShell от администратора):
choco install iverilog gtkwave -y

.\sim\run_sim.ps1    # основной тест
.\sim\run_fib.ps1    # Fibonacci
```

Сохраните скриншоты из GTKWave (`sim/wave.vcd`) для отчёта.

### 2. Синтез на ПЛИС (обязательно)

- Vivado или Quartus → top `synth/fpga_top.v` + `rtl/*.v`
- Для Basys3: `synth/constraints_basys3.xdc`
- В отчёт: LUT, FF, BRAM, Fmax, критический путь
- RTL Schematic — экспорт из Vivado после Synthesis

### 3. Git (когда будете готовы)

```powershell
cd processor
git init
git add .
git commit -m "BMSTU-16 processor core"
# создайте репозиторий на GitHub/GitLab и push
```

### 4. Текстовый отчёт

Структура: `report/REPORT_OUTLINE.md`
