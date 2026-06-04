# Запуск симуляции Icarus Verilog
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root

if (-not (Get-Command iverilog -ErrorAction SilentlyContinue)) {
    Write-Host "Icarus Verilog не найден. Установите:" -ForegroundColor Yellow
    Write-Host "  choco install iverilog -y" -ForegroundColor Cyan
    Write-Host "  choco install gtkwave -y" -ForegroundColor Cyan
    exit 1
}

Write-Host "Сборка программы..."
python tools/assembler.py programs/test_program.asm -o programs/test_program.hex
Copy-Item programs/test_program.hex rtl/test_program.hex -Force
Copy-Item programs/test_program.hex test_program.hex -Force

New-Item -ItemType Directory -Force -Path sim | Out-Null

Write-Host "Компиляция..."
iverilog -g2012 -o sim/cpu_sim.vvp `
    rtl/alu.v `
    rtl/register_file.v `
    rtl/program_counter.v `
    rtl/instruction_memory.v `
    rtl/data_memory.v `
    rtl/control_unit.v `
    rtl/cpu_top.v `
    tb/tb_cpu.v

Write-Host "Симуляция..."
vvp sim/cpu_sim.vvp | Tee-Object -FilePath sim/simulation.log

Write-Host "Waveform: sim/wave.vcd (откройте в GTKWave или Vivado)"
