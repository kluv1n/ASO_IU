# Курсовой проект: процессорное ядро BMSTU-16

Проектирование, верификация и реализация 16-битного процессорного ядра на Verilog (дисциплина «Вычислительные средства АСОИУ»).

## Структура репозитория

```
processor/
├── rtl/                 # Исходный код HDL
├── tb/                  # Testbench
├── programs/            # Ассемблерные программы и .hex
├── tools/               # Python-ассемблер
├── sim/                 # Скрипты и результаты симуляции
├── synth/               # Синтез (Vivado/Quartus)
├── docs/                # ISA, архитектура, диаграммы
└── report/              # Шаблоны для отчёта
```

## Быстрый старт (симуляция)

### 1. Установка инструментов (Windows)

```powershell
choco install iverilog gtkwave -y
```

Либо **Xilinx Vivado** / **Intel Quartus** для синтеза (см. `synth/README_SYNTH.md`).

### 2. Запуск тестов

```powershell
cd processor
.\sim\run_sim.ps1
```

Ожидаемый вывод: `ALL TESTS PASSED`.

### 3. Просмотр waveforms

После симуляции откроется GTKWave с файлом `sim/wave.vcd`, либо:

```powershell
gtkwave sim/wave.vcd
```

## Состав ядра

| Модуль | Файл |
|--------|------|
| ALU | `rtl/alu.v` |
| Регистровый файл | `rtl/register_file.v` |
| Управляющий автомат (Moore FSM) | `rtl/control_unit.v` |
| Top | `rtl/cpu_top.v` |

Архитектура: **Гарвардская**. Документация ISA: `docs/ISA_Manual.md`.

## Ассемблер

```powershell
python tools/assembler.py programs/fibonacci.asm -o programs/fib.hex
```

## Fibonacci

```powershell
.\sim\run_fib.ps1
```

Ожидается: `FIBONACCI PASSED`, `MEM[3] = 21`.

## Отчёт

См. `report/REPORT_OUTLINE.md` — структура по требованиям методички.
