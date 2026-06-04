# Basys 3 (Artix-7 xc7a35tcpg236-1) — пример, подстройте под свою плату
set_property PACKAGE_PIN W5 [get_ports clk_100mhz]
set_property IOSTANDARD LVCMOS33 [get_ports clk_100mhz]
create_clock -period 10.000 -name sys_clk -waveform {0 5} [get_ports clk_100mhz]

set_property PACKAGE_PIN U18 [get_ports btn_reset]
set_property IOSTANDARD LVCMOS33 [get_ports btn_reset]

set_property PACKAGE_PIN U16 [get_ports led_halt]
set_property IOSTANDARD LVCMOS33 [get_ports led_halt]
