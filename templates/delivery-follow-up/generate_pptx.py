#!/usr/bin/env python3
"""
TR Change System — Gerador de PPTX para Delivery Follow-up
Lê dados de um JSON e gera apresentação executiva no padrão Thomson Reuters.

Uso:
    python generate_pptx.py dados.json [saida.pptx]

Dependências:
    pip install python-pptx
"""

import json
import sys
from pathlib import Path
from datetime import datetime

try:
    from pptx import Presentation
    from pptx.util import Inches, Pt, Emu
    from pptx.dml.color import RGBColor
    from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
except ImportError:
    print("Erro: instale python-pptx com 'pip install python-pptx'")
    sys.exit(1)

# ── Paleta Thomson Reuters ──────────────────────────────────────
TR_GREEN_DARK = RGBColor(0x13, 0x3C, 0x2C)
TR_GREEN_MID  = RGBColor(0x1A, 0x5C, 0x3A)
WHITE         = RGBColor(0xFF, 0xFF, 0xFF)
GRAY_500      = RGBColor(0x6B, 0x72, 0x80)
GRAY_700      = RGBColor(0x37, 0x41, 0x51)
GRAY_900      = RGBColor(0x11, 0x18, 0x27)
SEM_GREEN     = RGBColor(0x22, 0xC5, 0x5E)
SEM_AMBER     = RGBColor(0xF5, 0x9E, 0x0B)
SEM_RED       = RGBColor(0xEF, 0x44, 0x44)
BLUE          = RGBColor(0x1E, 0x40, 0xAF)

SLIDE_WIDTH  = Inches(13.333)
SLIDE_HEIGHT = Inches(7.5)

STATUS_COLORS = {
    "green": SEM_GREEN,
    "amber": SEM_AMBER,
    "red":   SEM_RED,
    "blue":  BLUE,
}


def add_header(slide, label: str, title: str, meta: str = ""):
    """Adiciona barra verde no topo do slide."""
    header = slide.shapes.add_shape(
        1, Inches(0), Inches(0), SLIDE_WIDTH, Inches(1.2)
    )
    header.fill.solid()
    header.fill.fore_color.rgb = TR_GREEN_DARK
    header.line.fill.background()

    tf = header.text_frame
    tf.word_wrap = True
    tf.margin_top = Pt(14)
    tf.margin_left = Pt(40)

    p_label = tf.paragraphs[0]
    p_label.text = label.upper()
    p_label.font.size = Pt(8)
    p_label.font.color.rgb = WHITE
    p_label.font.bold = True
    p_label.space_after = Pt(4)

    p_title = tf.add_paragraph()
    p_title.text = title
    p_title.font.size = Pt(18)
    p_title.font.color.rgb = WHITE
    p_title.font.bold = True

    if meta:
        p_meta = tf.add_paragraph()
        p_meta.text = meta
        p_meta.font.size = Pt(10)
        p_meta.font.color.rgb = WHITE
        p_meta.space_before = Pt(4)


def add_kpi_box(slide, left, top, width, value, label, color=GRAY_900):
    """Adiciona card de KPI."""
    box = slide.shapes.add_shape(
        1, left, top, width, Inches(1.0)
    )
    box.fill.solid()
    box.fill.fore_color.rgb = WHITE
    box.line.color.rgb = RGBColor(0xE5, 0xE7, 0xEB)
    box.line.width = Pt(1)

    tf = box.text_frame
    tf.word_wrap = True
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER

    p_val = tf.paragraphs[0]
    p_val.text = str(value)
    p_val.font.size = Pt(28)
    p_val.font.bold = True
    p_val.font.color.rgb = color

    p_lbl = tf.add_paragraph()
    p_lbl.text = label.upper()
    p_lbl.font.size = Pt(7)
    p_lbl.font.color.rgb = GRAY_500
    p_lbl.alignment = PP_ALIGN.CENTER


def add_text_box(slide, left, top, width, height, text, font_size=10, bold=False, color=GRAY_700):
    """Adiciona caixa de texto simples."""
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.bold = bold
    p.font.color.rgb = color
    return tf


def add_footer(slide):
    """Rodapé padrão."""
    tb = slide.shapes.add_textbox(
        Inches(0), Inches(7.0), SLIDE_WIDTH, Inches(0.4)
    )
    tf = tb.text_frame
    p = tf.paragraphs[0]
    p.text = "Thomson Reuters · Delivery Follow-up · Confidencial"
    p.font.size = Pt(7)
    p.font.color.rgb = GRAY_500
    p.alignment = PP_ALIGN.CENTER


def build_slide_dashboard(prs, data):
    """Slide 1: Dashboard consolidado."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank

    programa = data.get("programa", "[Programa]")
    periodo = data.get("periodo", "[Período]")
    sprint = data.get("sprint", "")
    data_followup = data.get("data", datetime.now().strftime("%d/%m/%Y"))

    add_header(
        slide,
        "TR Change System · Delivery Follow-up",
        f"{programa} · Delivery Follow-up {periodo}",
        f"{sprint} · {data_followup} · Confidencial"
    )

    kpis = data.get("kpis", {})
    kpi_w = Inches(2.8)
    kpi_gap = Inches(0.25)
    start_x = Inches(0.7)
    kpi_y = Inches(1.5)

    kpi_defs = [
        ("assumidas", "Entregas Assumidas", BLUE),
        ("realizadas", "Entregas Realizadas", SEM_GREEN),
        ("bloqueadas", "Bloqueadas", SEM_RED),
        ("atrasadas", "Atrasadas", SEM_AMBER),
    ]

    for i, (key, label, color) in enumerate(kpi_defs):
        add_kpi_box(
            slide,
            start_x + i * (kpi_w + kpi_gap),
            kpi_y,
            kpi_w,
            kpis.get(key, 0),
            label,
            color
        )

    # Entregas concluídas
    y_entries = Inches(2.9)
    add_text_box(slide, Inches(0.7), y_entries, Inches(5.5), Inches(0.3),
                 "PRINCIPAIS ENTREGAS DO PERÍODO", font_size=8, bold=True, color=TR_GREEN_DARK)

    entregas = data.get("entregas_concluidas", [])
    for j, e in enumerate(entregas[:6]):
        add_text_box(
            slide,
            Inches(0.7), y_entries + Inches(0.35 + j * 0.35),
            Inches(5.5), Inches(0.3),
            f"  {e.get('frente', '')} — {e.get('descricao', '')}    {e.get('data', '')}",
            font_size=9, color=GRAY_700
        )

    # Riscos
    add_text_box(slide, Inches(6.8), y_entries, Inches(5.8), Inches(0.3),
                 "RISCOS PRINCIPAIS · PLANO DE AÇÃO", font_size=8, bold=True, color=SEM_RED)

    riscos = data.get("riscos", [])
    for j, r in enumerate(riscos[:4]):
        y_r = y_entries + Inches(0.35 + j * 0.6)
        add_text_box(
            slide,
            Inches(6.8), y_r,
            Inches(5.8), Inches(0.25),
            f"  {r.get('area', '')} — {r.get('descricao', '')}",
            font_size=9, bold=True, color=GRAY_900
        )
        add_text_box(
            slide,
            Inches(6.8), y_r + Inches(0.22),
            Inches(5.8), Inches(0.25),
            f"  → {r.get('plano', '')}",
            font_size=8, color=TR_GREEN_MID
        )

    add_footer(slide)


def build_slide_enablers(prs, data):
    """Slide 2: Enablers."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    add_header(slide, "Enablers", "Acompanhamento de Iniciativas Habilitadoras")

    enablers = data.get("enablers", [])
    y_start = Inches(1.6)

    headers = ["INICIATIVA", "STATUS", "PROGRESSO", "PREVISÃO", "OWNER", "OBSERVAÇÕES"]
    x_cols = [Inches(0.7), Inches(3.5), Inches(5.2), Inches(7.5), Inches(8.8), Inches(10.5)]
    w_cols = [Inches(2.6), Inches(1.5), Inches(2.0), Inches(1.2), Inches(1.5), Inches(2.2)]

    for i, h in enumerate(headers):
        add_text_box(slide, x_cols[i], y_start, w_cols[i], Inches(0.3),
                     h, font_size=7, bold=True, color=GRAY_500)

    for j, e in enumerate(enablers[:5]):
        y = y_start + Inches(0.4 + j * 0.45)
        add_text_box(slide, x_cols[0], y, w_cols[0], Inches(0.35),
                     e.get("nome", ""), font_size=9, bold=True, color=GRAY_900)
        add_text_box(slide, x_cols[1], y, w_cols[1], Inches(0.35),
                     e.get("status", ""), font_size=9, color=GRAY_700)
        add_text_box(slide, x_cols[2], y, w_cols[2], Inches(0.35),
                     f"{e.get('progresso', 0)}%", font_size=9, color=GRAY_700)
        add_text_box(slide, x_cols[3], y, w_cols[3], Inches(0.35),
                     e.get("previsao", ""), font_size=9, color=GRAY_700)
        add_text_box(slide, x_cols[4], y, w_cols[4], Inches(0.35),
                     e.get("owner", ""), font_size=9, color=GRAY_700)
        add_text_box(slide, x_cols[5], y, w_cols[5], Inches(0.35),
                     e.get("obs", ""), font_size=8, color=GRAY_500)

    add_footer(slide)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        print("\nGerando PPTX de exemplo com dados fictícios...")
        data = {
            "programa": "Produto Alpha",
            "periodo": "Q2 2026",
            "sprint": "Sprint 07",
            "data": datetime.now().strftime("%d/%m/%Y"),
            "kpis": {
                "assumidas": 30,
                "realizadas": 18,
                "bloqueadas": 3,
                "atrasadas": 9
            },
            "entregas_concluidas": [
                {"frente": "Frente A", "descricao": "Implementação do módulo de relatórios", "data": "01/04"},
                {"frente": "Frente B", "descricao": "Migração para nova versão do framework", "data": "03/04"},
                {"frente": "Frente C", "descricao": "Integração com API de parceiros", "data": "07/04"},
            ],
            "riscos": [
                {"area": "Frente A", "descricao": "Dependências cross-team afetam previsibilidade",
                 "plano": "Mapear dependências como risco desde o kick-off", "severidade": "amber"},
                {"area": "Geral", "descricao": "Itens avançados aguardando release",
                 "plano": "Redefinição estratégica de release", "severidade": "amber"},
                {"area": "Frente B", "descricao": "Blocker externo pendente",
                 "plano": "Repriorizar e definir nova data", "severidade": "red"},
            ],
            "enablers": [
                {"nome": "Design System", "status": "On Track", "progresso": 40, "previsao": "10/jun", "owner": "Time UX", "obs": "42/72 componentes prontos"},
                {"nome": "Testes de Performance", "status": "On Track", "progresso": 20, "previsao": "30/jul", "owner": "Delivery Managers", "obs": "Definição de baseline"},
                {"nome": "Pipeline CI/CD", "status": "Atenção", "progresso": 50, "previsao": "30/jul", "owner": "Techops + Eng.", "obs": "2 releases/semana"},
            ]
        }
        output = "delivery-follow-up-exemplo.pptx"
    else:
        json_path = Path(sys.argv[1])
        if not json_path.exists():
            print(f"Erro: arquivo '{json_path}' não encontrado.")
            sys.exit(1)
        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        output = sys.argv[2] if len(sys.argv) > 2 else json_path.stem + ".pptx"

    prs = Presentation()
    prs.slide_width = SLIDE_WIDTH
    prs.slide_height = SLIDE_HEIGHT

    build_slide_dashboard(prs, data)
    build_slide_enablers(prs, data)

    prs.save(output)
    print(f"PPTX gerado: {output}")


if __name__ == "__main__":
    main()
