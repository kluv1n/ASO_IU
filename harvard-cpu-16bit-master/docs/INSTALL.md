# Установка инструментов (Windows)

## Вариант A — открытые инструменты (симуляция)

### 1. Icarus Verilog + GTKWave

**Scoop** (без прав администратора, уже установлено на этой машине):

```powershell
scoop install iverilog
# gtkwave входит в пакет iverilog
```

**Chocolatey** (от имени администратора):

```powershell
# Если прошлая установка зависла — удалите lock-файл:
Remove-Item "C:\ProgramData\chocolatey\lib\f71b9ac6a3c2c0b35a83a36ef5342311575e7574" -Force -ErrorAction SilentlyContinue
choco install iverilog gtkwave -y
```

**Вручную:** скачайте установщик с http://bleyer.org/icarus/ и GTKWave с https://sourceforge.net/projects/gtkwave/

Проверка:

```powershell
iverilog -v
vvp
gtkwave --version
```

### 2. Запуск симуляции

```powershell
cd processor
.\sim\run_sim.ps1
```

## Вариант B — Xilinx Vivado (симуляция + синтез)

1. Установите Vivado WebPACK.
2. **Add Sources** → `rtl/*.v`, `tb/tb_cpu.v`.
3. **Run Behavioral Simulation**.
4. Для синтеза: top `synth/fpga_top.v` + `synth/constraints.xdc` (создайте под свою плату).

## Вариант C — Intel Quartus Prime Lite

Аналогично: добавить Verilog-файлы, запустить ModelSim-Altera или встроенный симулятор.

## Python (ассемблер)

Python 3 уже установлен. Дополнительных пакетов не требуется.
