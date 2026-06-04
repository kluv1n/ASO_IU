# Симуляция Fibonacci
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root

if (-not (Get-Command iverilog -ErrorAction SilentlyContinue)) {
    Write-Host "Install Icarus Verilog - see docs/INSTALL.md" -ForegroundColor Yellow
    exit 1
}

python tools/assembler.py programs/fibonacci.asm -o programs/test_program.hex
New-Item -ItemType Directory -Force -Path sim | Out-Null

iverilog -g2012 -o sim/fib_sim.vvp rtl/*.v tb/tb_fib.v
vvp sim/fib_sim.vvp | Tee-Object sim/fib_simulation.log
Write-Host "Waveform: sim/wave_fib.vcd"
