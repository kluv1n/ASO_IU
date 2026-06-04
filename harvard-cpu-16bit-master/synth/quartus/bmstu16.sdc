# временные ограничения для синтеза (DE2-115: 50 МГц clock)
create_clock -name {clk_100mhz} -period 20.000 -waveform {0.000 10.000} [get_ports {clk_100mhz}]
