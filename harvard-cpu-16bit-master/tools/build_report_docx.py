#!/usr/bin/env python3
"""Генерация Word-отчёта по курсовой BMSTU-16."""
from pathlib import Path
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "ИУ5-65Б_Отчет_BMSTU16_Процессор.docx"

INSTR_TABLE = [
    (0, "LOAD R1, R0, #10", "620A", "R1 = MEM[10] = 10"),
    (1, "LOAD R2, R0, #11", "640B", "R2 = MEM[11] = 3"),
    (2, "ADD R3, R1, R2", "0650", "R3 = 13"),
    (3, "SUB R4, R1, R2", "1850", "R4 = 7"),
    (4, "AND R5, R1, R2", "2A50", "R5 = 2"),
    (5, "OR R6, R1, R2", "3C50", "R6 = 11"),
    (6, "XOR R7, R1, R2", "4E50", "R7 = 9"),
    (7, "NOT R5, R1", "5A40", "R5 = 0xFFF5"),
    (8, "STORE R3, R0, #12", "760C", "MEM[12] = 13"),
    (9, "LOAD R6, R0, #12", "6C0C", "R6 = 13"),
    (10, "BEQ R3, R6, ok", "9CC1", "ветвление"),
    (11, "ADD R7, R0, R0", "0E00", "не выполняется"),
    (12, "JUMP done", "800E", "переход"),
    (13, "ADD R1, R0, R0", "0200", "skip"),
    (14, "HALT", "F000", "останов"),
]


def set_doc_defaults(doc):
    style = doc.styles["Normal"]
    font = style.font
    font.name = "Times New Roman"
    font.size = Pt(14)
    rfonts = style.element.rPr.rFonts if style.element.rPr is not None else None
    if rfonts is None:
        rPr = style.element.get_or_add_rPr()
        rfonts = OxmlElement("w:rFonts")
        rPr.append(rfonts)
    rfonts.set(qn("w:ascii"), "Times New Roman")
    rfonts.set(qn("w:hAnsi"), "Times New Roman")
    rfonts.set(qn("w:cs"), "Times New Roman")
    pf = style.paragraph_format
    pf.line_spacing = 1.5
    pf.first_line_indent = Cm(1.25)


def add_center(doc, text, size=14, bold=False):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(size)
    r.bold = bold
    return p


def add_heading(doc, text, level=1):
    h = doc.add_heading(text, level=level)
    for r in h.runs:
        r.font.name = "Times New Roman"
        r.font.color.rgb = RGBColor(0, 0, 0)
    return h


def add_para(doc, text, bold=False, indent=True):
    p = doc.add_paragraph()
    if indent:
        p.paragraph_format.first_line_indent = Cm(1.25)
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(14)
    r.bold = bold
    return p


def add_table(doc, headers, rows):
    t = doc.add_table(rows=1 + len(rows), cols=len(headers))
    t.style = "Table Grid"
    for i, h in enumerate(headers):
        cell = t.rows[0].cells[i]
        cell.text = h
        for p in cell.paragraphs:
            for r in p.runs:
                r.bold = True
                r.font.name = "Times New Roman"
                r.font.size = Pt(12)
    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            t.rows[ri + 1].cells[ci].text = str(val)
            for p in t.rows[ri + 1].cells[ci].paragraphs:
                for r in p.runs:
                    r.font.name = "Times New Roman"
                    r.font.size = Pt(12)
    doc.add_paragraph()
    return t


def add_code(doc, path, max_lines=None):
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if max_lines:
        lines = lines[:max_lines]
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.5)
    p.paragraph_format.first_line_indent = Cm(0)
    r = p.add_run("\n".join(lines))
    r.font.name = "Courier New"
    r.font.size = Pt(9)


def add_figure_placeholder(doc, num, title, hint):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    r = p.add_run(f"\n[ ВСТАВИТЬ РИСУНОК {num} ]\n{hint}\n")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.italic = True
    r.font.color.rgb = RGBColor(128, 128, 128)
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.first_line_indent = Cm(0)
    cr = cap.add_run(f"Рисунок {num} — {title}")
    cr.font.name = "Times New Roman"
    cr.font.size = Pt(14)
    doc.add_paragraph()


def title_page(doc):
    for _ in range(3):
        doc.add_paragraph()
    add_center(doc, "Министерство науки и высшего образования Российской Федерации", 12)
    add_center(doc, "Федеральное государственное автономное образовательное учреждение", 12)
    add_center(doc, "высшего образования", 12)
    add_center(doc, "«Московский государственный технический университет", 12)
    add_center(doc, "имени Н.Э. Баумана", 12)
    add_center(doc, "(национальный исследовательский университет)»", 12)
    add_center(doc, "(МГТУ им. Н.Э. Баумана)", 12)
    doc.add_paragraph()
    add_center(doc, "Факультет информатика и системы управления", 12)
    add_center(doc, "Кафедра «Вычислительные средства автоматизированных систем", 12)
    add_center(doc, "управления» (ВС АСОИУ)", 12)
    for _ in range(4):
        doc.add_paragraph()
    add_center(doc, "КУРСОВАЯ РАБОТА", 16, bold=True)
    doc.add_paragraph()
    add_center(doc, "по дисциплине «Вычислительные средства АСОИУ»", 14)
    add_center(doc, "на тему:", 14)
    doc.add_paragraph()
    add_center(
        doc,
        "«Проектирование, верификация и реализация процессорного ядра на языке Verilog»",
        14,
        bold=True,
    )
    for _ in range(5):
        doc.add_paragraph()
    add_center(doc, "Студент группы ИУ5-___   ___________________   / _____________ /", 14)
    add_center(doc, "(подпись)          (Ф.И.О.)", 10)
    doc.add_paragraph()
    add_center(doc, "Руководитель   ___________________   / _____________ /", 14)
    add_center(doc, "(подпись)          (Ф.И.О.)", 10)
    for _ in range(3):
        doc.add_paragraph()
    add_center(doc, "Москва, 2026", 14)
    doc.add_page_break()


def assignment_page(doc):
    add_center(doc, "ЗАДАНИЕ", 16, bold=True)
    add_center(doc, "на выполнение курсовой работы", 14)
    doc.add_paragraph()
    add_para(doc, "Студент группы ИУ5-___  _________________________________  (Ф.И.О.)", indent=False)
    add_para(doc, "Тема работы: Проектирование, верификация и реализация процессорного ядра на языке Verilog.", indent=False)
    doc.add_paragraph()
    add_para(doc, "Исходные данные: методические указания по дисциплине «Вычислительные средства АСОИУ».", indent=False)
    add_para(doc, "Содержание расчётно-пояснительной записки:", indent=False)
    for item in [
        "описание разработанной системы команд (ISA);",
        "схема архитектуры процессора;",
        "листинги ключевых модулей на HDL;",
        "описание методики тестирования и временные диаграммы;",
        "отчёт о синтезе (ресурсы, частота);",
        "выводы.",
    ]:
        add_para(doc, item, indent=False)
    doc.add_paragraph()
    add_para(doc, "Перечень графического материала: структурная схема, диаграмма FSM, waveforms, RTL schematic.", indent=False)
    doc.add_paragraph()
    add_para(doc, "Дата выдачи задания: «___» _____________ 2026 г.", indent=False)
    doc.add_paragraph()
    add_para(doc, "Руководитель _________________  / _________________ /", indent=False)
    add_para(doc, "Студент      _________________  / _________________ /", indent=False)
    doc.add_page_break()


def main():
    doc = Document()
    set_doc_defaults(doc)

    title_page(doc)
    assignment_page(doc)

    # Реферат
    add_heading(doc, "РЕФЕРАТ", 1)
    add_para(doc, "Объём работы: ___ л., 7 рис., 6 табл., 7 источников.")
    add_para(doc, "Ключевые слова: процессорное ядро, Verilog, ISA, FSM, testbench, синтез, ПЛИС, Quartus.")
    add_para(
        doc,
        "Краткое содержание: спроектировано 16-битное ядро BMSTU-16 с Гарвардской архитектурой, "
        "11 командами и управляющим автоматом Moore. Выполнены верификация (Icarus Verilog) "
        "и синтез (Quartus Prime Lite, MAX 10).",
    )
    doc.add_page_break()

    # Содержание
    add_heading(doc, "СОДЕРЖАНИЕ", 1)
    for i, t in enumerate(
        [
            "Введение",
            "Описание разработанной системы команд (ISA)",
            "Архитектура процессора",
            "Структурная схема и диаграмма состояний FSM",
            "Листинги ключевых модулей HDL",
            "Методика тестирования и результаты симуляции",
            "Отчёт о синтезе",
            "Программно-аппаратная интеграция",
            "Заключение",
            "Список использованных источников",
            "Приложения",
        ],
        1,
    ):
        add_para(doc, f"{i}. {t}", indent=False)
    doc.add_page_break()

    # 1 Введение
    add_heading(doc, "1 Введение", 1)
    add_para(
        doc,
        "Цель работы — получение практических навыков RTL-проектирования, описания цифровых устройств "
        "на языке Verilog, верификации логики и синтеза для программируемых логических интегральных схем (ПЛИС).",
    )
    add_para(doc, "Задачи работы:", bold=True)
    for t in [
        "спроектировать собственную систему команд (ISA);",
        "реализовать процессорное ядро (ALU, Register File, Control Unit, Top);",
        "провести верификацию (testbench, waveforms);",
        "выполнить синтез и оценить LUT, FF, Fmax;",
        "разработать ассемблер и тестовую программу.",
    ]:
        add_para(doc, t)
    add_para(
        doc,
        "Объект разработки — учебное 16-битное ядро BMSTU-16 с Гарвардской архитектурой. "
        "Инструменты: Verilog, Icarus Verilog, GTKWave, Intel Quartus Prime 25.1 Lite, Python 3.",
    )

    # 2 ISA
    add_heading(doc, "2 Описание разработанной системы команд (ISA)", 1)
    add_heading(doc, "2.1 Общие параметры", 2)
    add_table(
        doc,
        ["Параметр", "Значение"],
        [
            ("Архитектура", "Гарвардская"),
            ("Разрядность данных", "16 бит"),
            ("Разрядность команды", "16 бит"),
            ("Регистровый файл", "8 регистров R0–R7"),
            ("Регистр R0", "Всегда 0, запись игнорируется"),
            ("Память команд / данных", "256×16 бит"),
            ("Управление", "FSM Moore, многоцикловое исполнение"),
        ],
    )

    add_heading(doc, "2.2 Таблица команд", 2)
    add_table(
        doc,
        ["Opcode", "Мнемоника", "Описание"],
        [
            ("0000", "ADD", "rd ← rs1 + rs2"),
            ("0001", "SUB", "rd ← rs1 − rs2"),
            ("0010", "AND", "rd ← rs1 & rs2"),
            ("0011", "OR", "rd ← rs1 | rs2"),
            ("0100", "XOR", "rd ← rs1 ^ rs2"),
            ("0101", "NOT", "rd ← ~rs1"),
            ("0110", "LOAD", "rd ← MEM[rs1 + imm6]"),
            ("0111", "STORE", "MEM[rs1 + imm6] ← rs2"),
            ("1000", "JUMP", "PC ← address[11:0]"),
            ("1001", "BEQ", "если rs1=rs2, PC ← PC+1+imm6"),
            ("1111", "HALT", "останов процессора"),
        ],
    )

    add_heading(doc, "2.3 Тестовая программа", 2)
    add_para(doc, "Таблица 1 — Машинные коды тестовой программы")
    add_table(
        doc,
        ["№", "Мнемоника", "Hex", "Комментарий"],
        [(str(a), b, c, d) for a, b, c, d in INSTR_TABLE],
    )

    # 3 Architecture
    add_heading(doc, "3 Архитектура процессора", 1)
    add_para(
        doc,
        "Выбрана Гарвардская архитектура: память команд и память данных разделены. "
        "Операционный автомат включает PC, instruction memory, register file, ALU, data memory. "
        "Управляющий автомат реализован как конечный автомат Moore.",
    )
    add_para(doc, "Цикл исполнения: FETCH → DECODE → EXEC → (MEM) → WRITEBACK → FETCH.", bold=False)

    # 4 Schemes
    add_heading(doc, "4 Структурная схема и диаграмма состояний FSM", 1)
    add_figure_placeholder(
        doc, 1, "Структурная схема процессора BMSTU-16",
        "Скриншот диаграммы из docs/ARCHITECTURE.md (блоки PC, IM, RF, ALU, DM, CU)",
    )
    add_figure_placeholder(
        doc, 2, "Диаграмма состояний управляющего автомата (Moore)",
        "Скриншот stateDiagram из docs/ARCHITECTURE.md",
    )
    add_figure_placeholder(
        doc, 3, "RTL-схема синтезированного ядра",
        "Quartus: D:\\bmstu16_synth\\quartus\\bmstu16.qpf → Tools → RTL Viewer → fpga_top → cpu_top",
    )

    # 5 Listings
    add_heading(doc, "5 Листинги ключевых модулей HDL", 1)
    add_heading(doc, "5.1 Модуль ALU (rtl/alu.v)", 2)
    add_code(doc, ROOT / "rtl" / "alu.v")
    add_heading(doc, "5.2 Регистровый файл (rtl/register_file.v)", 2)
    add_code(doc, ROOT / "rtl" / "register_file.v")
    add_heading(doc, "5.3 Управляющий автомат (rtl/control_unit.v)", 2)
    add_code(doc, ROOT / "rtl" / "control_unit.v", max_lines=90)
    add_para(doc, "... (полный листинг — в приложении А)")
    add_heading(doc, "5.4 Верхний уровень (rtl/cpu_top.v)", 2)
    add_code(doc, ROOT / "rtl" / "cpu_top.v", max_lines=60)
    add_para(doc, "... (полный листинг — в приложении А)")

    # 6 Testing
    add_heading(doc, "6 Методика тестирования и результаты симуляции", 1)
    add_para(
        doc,
        "Верификация выполнена в среде Icarus Verilog с testbench tb/tb_cpu.v. "
        "Память данных инициализируется: mem[10]=10, mem[11]=3. После HALT проверяются регистры.",
    )
    add_para(doc, "Таблица 2 — Результаты автоматической проверки")
    add_table(
        doc,
        ["Проверка", "Ожидаемо", "Получено", "Статус"],
        [
            ("R1", "0x000A", "0x000A", "PASS"),
            ("R2", "0x0003", "0x0003", "PASS"),
            ("R3", "0x000D", "0x000D", "PASS"),
            ("R4", "0x0007", "0x0007", "PASS"),
            ("R5", "0xFFF5", "0xFFF5", "PASS"),
            ("R6", "0x000D", "0x000D", "PASS"),
            ("R7", "0x0009", "0x0009", "PASS"),
            ("MEM[12]", "0x000D", "0x000D", "PASS"),
        ],
    )
    add_para(doc, "Итог: ALL TESTS PASSED (53 такта) — sim/simulation.log.")
    add_figure_placeholder(
        doc, 4, "Временные диаграммы симуляции",
        "Скриншот GTKWave: sim/wave.vcd (clk, ir, pc, state, rdata, wdata, we, halted)",
    )
    add_figure_placeholder(
        doc, 5, "Симуляция программы Fibonacci (опционально)",
        "Скриншот GTKWave: sim/wave_fib.vcd",
    )

    # 7 Synthesis
    add_heading(doc, "7 Отчёт о синтезе", 1)
    add_para(doc, "Синтез выполнен в Quartus Prime 25.1 Lite для ПЛИС Intel MAX 10 (10M08SAU169C8G).")
    add_para(doc, "Таблица 3 — Использование ресурсов ПЛИС")
    add_table(
        doc,
        ["Ресурс", "Использовано", "Всего", "%"],
        [
            ("Logic Elements", "5434", "8064", "67"),
            ("Combinational ALUT", "3341", "8064", "41"),
            ("Registers (FF)", "4243", "8064", "53"),
            ("Memory bits (M9K)", "0", "387072", "0"),
            ("I/O pins", "3", "130", "2"),
        ],
    )
    add_para(doc, "Таблица 4 — Результаты Timing Analyzer")
    add_table(
        doc,
        ["Условия", "Setup Slack", "Hold Slack"],
        [
            ("Slow 85°C (worst)", "−0.151 ns", "+0.360 ns"),
            ("Slow 0°C", "+0.604 ns", "+0.322 ns"),
            ("Fast 0°C", "+12.014 ns", "+0.151 ns"),
        ],
    )
    add_para(doc, "Оценка Fmax (worst-case): около 47–50 МГц при целевых 50 МГц.")
    add_figure_placeholder(doc, 6, "Отчёт Fitter Summary (Quartus)", "Скрин: synth/quartus/reports/bmstu16.fit.summary")
    add_figure_placeholder(doc, 7, "Сводка Timing Analyzer", "Скрин: synth/quartus/reports/bmstu16.sta.summary")

    # 8 Fib
    add_heading(doc, "8 Программно-аппаратная интеграция", 1)
    add_para(doc, "Разработан ассемблер tools/assembler.py. Программа Fibonacci вычисляет F(8)=21.")
    add_para(doc, "Результат: FIBONACCI PASSED, MEM[3]=21 (sim/fib_simulation.log).")
    add_code(doc, ROOT / "programs" / "fibonacci.asm")

    # 9 Conclusion
    add_heading(doc, "9 Заключение", 1)
    add_para(
        doc,
        "В работе спроектировано процессорное ядро BMSTU-16, проведена успешная верификация "
        "и синтез для ПЛИС MAX 10. Занято 67% логических элементов, Fmax около 47–50 МГц. "
        "Перспективы: блоковая память M9K, конвейеризация, расширение ISA.",
    )

    # Sources
    add_heading(doc, "Список использованных источников", 1)
    for i, s in enumerate(
        [
            "Методические указания по дисциплине «Вычислительные средства АСОИУ».",
            "IEEE Std 1364-2005 Verilog HDL.",
            "Icarus Verilog Documentation. URL: https://steveicarus.github.io/iverilog/",
            "Intel Quartus Prime Lite Edition User Guide.",
            "Палькин Н.П. Проектирование цифровых устройств на основе ПЛИС.",
            "Хармати И. Архитектура процессоров ЭВМ.",
            "Материалы лекций по дисциплине ВС АСОИУ.",
        ],
        1,
    ):
        add_para(doc, f"{i}. {s}", indent=False)

    add_heading(doc, "Приложения", 1)
    add_para(doc, "Приложение А — Полные листинги Verilog (папка rtl/)", indent=False)
    add_para(doc, "Приложение Б — Testbench (папка tb/)", indent=False)
    add_para(doc, "Приложение В — Программы и hex-файлы (папка programs/)", indent=False)
    add_para(doc, "Приложение Г — Лог симуляции simulation.log", indent=False)
    add_para(doc, "Приложение Д — Отчёты Quartus (synth/quartus/reports/)", indent=False)
    add_para(doc, "Приложение Е — Ссылка на Git-репозиторий: _________________________", indent=False)

    doc.save(OUT)
    print(f"Saved: {OUT}")


if __name__ == "__main__":
    main()
