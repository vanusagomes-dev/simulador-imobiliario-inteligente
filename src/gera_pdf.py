# ============================================================
# Sistema: Simulador Imobiliário
# Arquivo: src/gera_pdf.py
# Descrição: Geração do relatório PDF da simulação
# Versão: 1.0
# Autora: Vanusagomes-dev
# ============================================================

from pathlib import Path
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER


BASE_DIR = Path(__file__).resolve().parent.parent
PASTA_PDF = BASE_DIR / "reports" / "PDF"


def criar_relatorio_pdf(resultado):
    """
    Cria um relatório PDF com os dados da simulação.

    Retorna o caminho do arquivo gerado.
    """

    PASTA_PDF.mkdir(parents=True, exist_ok=True)

    cliente = resultado.get("cliente", {})
    enquadramento = resultado.get("enquadramento", {})
    financiamento = resultado.get("financiamento", {})

    arquivo = (
        PASTA_PDF
        / f"simulacao_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
    )

    estilos = getSampleStyleSheet()

    titulo = estilos["Title"]
    titulo.alignment = TA_CENTER

    normal = estilos["Normal"]

    documento = SimpleDocTemplate(
        str(arquivo),
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40,
    )

    elementos = []

    elementos.append(
        Paragraph(
            "SIMULADOR IMOBILIÁRIO INTELIGENTE",
            titulo,
        )
    )

    elementos.append(Spacer(1, 20))

    elementos.append(
        Paragraph(
            f"<b>Cliente:</b> {cliente.get('nome', '')}",
            normal,
        )
    )

    elementos.append(
        Paragraph(
            f"<b>Renda familiar:</b> R$ {cliente.get('renda_familiar', 0):,.2f}",
            normal,
        )
    )

    elementos.append(
        Paragraph(
            f"<b>Idade:</b> {cliente.get('idade', 0)} anos",
            normal,
        )
    )

    elementos.append(Spacer(1, 12))

    elementos.append(
        Paragraph(
            f"<b>Enquadramento:</b> "
            f"{enquadramento.get('mcmv', {}).get('faixa', '')}",
            normal,
        )
    )

    elementos.append(
        Paragraph(
            f"<b>Renda per capita:</b> "
            f"R$ {enquadramento.get('renda_per_capita', 0):,.2f}",
            normal,
        )
    )

    elementos.append(Spacer(1, 12))

    elementos.append(
        Paragraph(
            f"<b>Valor financiado:</b> "
            f"R$ {financiamento.get('valor_estimado_financiado', 0):,.2f}",
            normal,
        )
    )

    elementos.append(
        Paragraph(
            f"<b>Subsídio estimado:</b> "
            f"R$ {financiamento.get('subsidio_estimado', 0):,.2f}",
            normal,
        )
    )

    elementos.append(
        Paragraph(
            f"<b>FGTS informado:</b> "
            f"R$ {financiamento.get('fgts_informado', 0):,.2f}",
            normal,
        )
    )

    elementos.append(
        Paragraph(
            f"<b>Entrada estimada:</b> "
            f"R$ {financiamento.get('entrada_estimada', 0):,.2f}",
            normal,
        )
    )

    elementos.append(
        Paragraph(
            f"<b>Parcela estimada:</b> "
            f"R$ {financiamento.get('parcela_estimada', 0):,.2f}",
            normal,
        )
    )

    elementos.append(
        Paragraph(
            f"<b>Prazo:</b> "
            f"{financiamento.get('prazo_meses', 0)} meses",
            normal,
        )
    )

    elementos.append(Spacer(1, 20))

    elementos.append(
        Paragraph(
            "Documento gerado automaticamente pelo Simulador Imobiliário.",
            normal,
        )
    )

    documento.build(elementos)

    return arquivo
