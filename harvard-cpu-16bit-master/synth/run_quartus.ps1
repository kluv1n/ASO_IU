# Синтез BMSTU-16 в Quartus (обход кириллицы в пути OneDrive)
$ErrorActionPreference = "Stop"
$SrcRoot = Split-Path -Parent $PSScriptRoot
$BuildRoot = "D:\bmstu16_synth"
$Quartus = if ($env:QUARTUS_ROOT) { Join-Path $env:QUARTUS_ROOT "quartus_sh.exe" } else { "D:\altera_lite\quartus\bin64\quartus_sh.exe" }

if (-not (Test-Path $Quartus)) { Write-Host "quartus_sh.exe not found: $Quartus"; exit 1 }

Write-Host "Build dir: $BuildRoot"
if (Test-Path $BuildRoot) {
    Remove-Item $BuildRoot -Recurse -Force -ErrorAction SilentlyContinue
}
New-Item -ItemType Directory -Path "$BuildRoot\rtl", "$BuildRoot\programs", "$BuildRoot\quartus" -Force | Out-Null

Copy-Item "$SrcRoot\rtl\*.v" "$BuildRoot\rtl\"
Copy-Item "$SrcRoot\programs\test_program.hex" "$BuildRoot\rtl\test_program.hex" -Force
Copy-Item "$SrcRoot\synth\fpga_top.v" "$BuildRoot\"
Copy-Item "$SrcRoot\synth\quartus\bmstu16.qpf" "$BuildRoot\quartus\"
Copy-Item "$SrcRoot\synth\quartus\bmstu16.sdc" "$BuildRoot\quartus\"

# QSF с путями для ASCII build dir
$qsf = @"
set_global_assignment -name FAMILY "MAX 10"
set_global_assignment -name DEVICE 10M08SAU169C8G
set_global_assignment -name TOP_LEVEL_ENTITY fpga_top
set_global_assignment -name PROJECT_OUTPUT_DIRECTORY output_files
set_global_assignment -name VERILOG_FILE ../rtl/alu.v
set_global_assignment -name VERILOG_FILE ../rtl/register_file.v
set_global_assignment -name VERILOG_FILE ../rtl/program_counter.v
set_global_assignment -name VERILOG_FILE ../rtl/instruction_memory.v
set_global_assignment -name VERILOG_FILE ../rtl/data_memory.v
set_global_assignment -name VERILOG_FILE ../rtl/control_unit.v
set_global_assignment -name VERILOG_FILE ../rtl/cpu_top.v
set_global_assignment -name VERILOG_FILE ../fpga_top.v
set_global_assignment -name SEARCH_PATH ../rtl
set_global_assignment -name SDC_FILE bmstu16.sdc
"@
$qsf | Set-Content "$BuildRoot\quartus\bmstu16.qsf" -Encoding ASCII

Set-Location $SrcRoot
python tools/assembler.py programs/test_program.asm -o "$BuildRoot\programs\test_program.hex"

Set-Location "$BuildRoot\quartus"
Write-Host "Quartus compile..."
& $Quartus --flow compile bmstu16
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

$DestReports = Join-Path $SrcRoot "synth\quartus\reports"
New-Item -ItemType Directory -Force -Path $DestReports | Out-Null
$OutDir = Join-Path "$BuildRoot\quartus" "output_files"
Get-ChildItem $OutDir -ErrorAction SilentlyContinue | Copy-Item -Destination $DestReports -Force

Write-Host "Reports copied to: $DestReports"
Get-Content (Join-Path $OutDir "bmstu16.fit.summary") -ErrorAction SilentlyContinue
Get-Content (Join-Path $OutDir "bmstu16.sta.summary") -ErrorAction SilentlyContinue | Select-Object -First 30
