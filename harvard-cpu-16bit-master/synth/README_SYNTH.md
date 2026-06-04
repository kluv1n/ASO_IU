# Синтез для ПЛИС

## Xilinx Vivado (рекомендуется)

1. Установите [Vivado WebPACK](https://www.xilinx.com/support/download.html).
2. Создайте проект RTL для `xc7a35tcpg236-1` (Basys3) или вашей ПЛИС.
3. Добавьте все файлы из `rtl/`, top — `cpu_top`.
4. Для памяти команд замените `$readmemh` на IP Block Memory или оставьте distributed RAM.
5. Запустите **Synthesis → Implementation → Generate Bitstream**.
6. Сохраните отчёты:
   - `Utilization Report` — LUT, FF, BRAM
   - `Timing Summary` — Fmax, критический путь

### Ограничения (пример Basys3)

Создайте `synth/constraints.xdc`:

```tcl
set_property PACKAGE_PIN W5 [get_ports clk]
create_clock -period 10.000 -name sys_clk [get_ports clk]
set_property PACKAGE_PIN U18 [get_ports rst]
```

Добавьте порты `clk`, `rst` на top для платы (обёртка `fpga_top.v`).

## Intel Quartus Prime Lite

1. New Project → семейство Cyclone IV / V.
2. Assignment → Files → добавить `rtl/*.v`.
3. Analysis & Synthesis → Fitter → Timing Analyzer.
4. Экспорт отчётов: `Flow Summary`, `Fmax Summary`.

## Что включить в отчёт

| Раздел | Источник |
|--------|----------|
| LUT / FF / BRAM | Utilization Report |
| Fmax | Timing Summary (Worst Negative Slack → Fmax) |
| Критический путь | Timing → Report Timing |

## Примечание

Текущий `instruction_memory` использует `$readmemh` — для синтеза создайте `fpga_top.v` с синхронной BRAM IP или оставьте как inferred ROM (малый объём 256×16).
