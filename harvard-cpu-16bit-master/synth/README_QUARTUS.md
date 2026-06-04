# Синтез в Intel Quartus

## Быстрый запуск

```powershell
cd processor
.\synth\run_quartus.ps1
```

Если Quartus не в PATH:

```powershell
$env:QUARTUS_ROOT = "C:\intelFPGA_lite\23.1std\quartus\bin64"   # ваш путь
.\synth\run_quartus.ps1
```

## Открыть в GUI

1. **File → Open Project** → `synth/quartus/bmstu16.qpf`
2. **Processing → Start Compilation**
3. **Tools → Netlist Viewers → RTL Viewer** — схема для отчёта

## Плата

**Плата не нужна** — синтез на MAX 10 `10M08SAU169C8G` (Quartus Lite).

Quartus: `D:\altera_lite\quartus\bin64`

Отчёт: `synth/quartus/reports/SYNTHESIS_REPORT.md`

## Отчёты для курсовой

После компиляции смотрите `synth/quartus/reports/`:

| Файл | Содержимое |
|------|------------|
| `bmstu16.fit.summary` | LUT, FF, память (блоки) |
| `bmstu16.sta.summary` | Fmax, Slack |
| `bmstu16.map.summary` | Результаты синтеза |

Скриншот **RTL Viewer**:** `cpu_top` → вставить в отчёт как «RTL Schematic».

## Примечание

Память команд инициализируется из `programs/test_program.hex` через `$readmemh` — Quartus выведет её в M9K/ROM.
