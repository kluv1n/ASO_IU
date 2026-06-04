# Отчёт о синтезе — BMSTU-16

**Дата:** 23.05.2026  
**САПР:** Quartus Prime 25.1 Lite Edition  
**ПЛИС:** Intel MAX 10 `10M08SAU169C8G` (синтез без привязки к плате)  
**Top-level:** `fpga_top`

> Плата не требовалась: для курсовой достаточно отчёта синтеза и timing.  
> Устройство выбрано из стандартного набора Quartus Lite.

## Использование ресурсов

| Ресурс | Использовано | Доступно | % |
|--------|-------------|----------|---|
| Logic Elements (LUT+FF) | **5 434** | 8 064 | **67 %** |
| Combinational functions | 3 341 | 8 064 | 41 % |
| Dedicated logic registers (FF) | **4 243** | 8 064 | **53 %** |
| Memory bits (M9K/BRAM) | **0** | 387 072 | 0 % |
| Pins | 3 | 130 | 2 % |
| DSP (9-bit mult.) | 0 | 48 | 0 % |
| PLL | 0 | 1 | 0 % |

**Примечание:** память команд и данных реализована как **распределённая логика** (distributed RAM), а не блоковая память — типично для учебных ядер с `$readmemh` и асинхронным чтением.

## Тaktовая частота (Timing Analyzer)

Ограничение в SDC: `create_clock -period 20.000` → **50 МГц** (целевая).

| Модель | Setup Slack | Fmax (оценка) |
|--------|-------------|---------------|
| Slow 85°C (worst) | **−0.151 ns** | ~**47 МГц** (не укладывается в 50 МГц) |
| Slow 0°C | +0.604 ns | ~53 МГц |
| Fast 0°C | +12.014 ns | >100 МГц |

**Worst-case Fmax** при 85°C: примерно **1 / (20 ns − 0.151 ns) ≈ 50.8 МГц** с учётом slack, но с отрицательным slack на worst corner — для отчёта указать **~47–50 МГц** и рекомендацию снизить частоту до **40 МГц** или оптимизировать критический путь.

**Hold slack:** +0.360 ns — OK.

## Критический путь

См. файл `bmstu16.sta.rpt` в этой папке (после копирования полного rpt).  
На worst setup нарушение −0.151 ns — путь от тактового домена `clk_100mhz` через комбинационную логику FSM/ALU.

## RTL Schematic

В Quartus GUI:
1. Открыть `D:\bmstu16_synth\quartus\bmstu16.qpf`
2. **Tools → Netlist Viewers → RTL Viewer**
3. Скриншот иерархии `fpga_top` → `cpu_top` → модули

## Файлы отчётов

```
synth/quartus/reports/
  bmstu16.fit.summary   — ресурсы
  bmstu16.sta.summary   — timing
  bmstu16.map.summary   — synthesis
  bmstu16.flow.rpt      — общий flow
```

## Повторный запуск синтеза

```powershell
cd processor
.\synth\run_quartus.ps1
```

Quartus: `D:\altera_lite\quartus\bin64`  
Сборка копируется в `D:\bmstu16_synth` (из-за кириллицы в пути OneDrive).
