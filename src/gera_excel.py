# ============================================================
# Sistema: Simulador Imobiliário
# Arquivo: src/gera_excel.py
# Descrição: Geração do relatório Excel da simulação
# Autora: Vanusagomes-dev
# ============================================================

from pathlib import Path
from datetime import datetime
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment


BASE_DIR = Path(__file__).resolve().parent.parent
PASTA_EXCEL = BASE_DIR / "reports" / "Excel"


def criar_planilha_excel(resultado):
    """
    Cria uma planilha Excel com os dados da simulação.

    Retorna o caminho do arquivo gerado.
    """

    PASTA_EXCEL.mkdir(parents=True, exist_ok=True)

    cliente = resultado.get("cliente", {})
    enquadramento = resultado.get("enquadramento", {})
    financiamento = resultado.get("financiamento", {})

    arquivo = (
        PASTA_EXCEL
        / f"simulacao_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
    )

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Simulação"

    dados = [
        ("SIMULADOR IMOBILIÁRIO", ""),
        ("", ""),
        ("Cliente", cliente.get("nome", "")),
        ("Renda familiar", cliente.get("renda_familiar", 0)),
        ("Idade", cliente.get("idade", 0)),
        ("", ""),
        ("Enquadramento", enquadramento.get("mcmv", {}).get("faixa", "")),
        ("Renda per capita", enquadramento.get("renda_per_capita", 0)),
        ("", ""),
        ("Valor financiado", financiamento.get("valor_estimado_financiado", 0)),
        ("Subsídio estimado", financiamento.get("subsidio_estimado", 0)),
        ("FGTS informado", financiamento.get("fgts_informado", 0)),
        ("Entrada estimada", financiamento.get("entrada_estimada", 0)),
        ("Parcela estimada", financiamento.get("parcela_estimada", 0)),
        ("Prazo de financiamento (meses)", financiamento.get("prazo_meses", 0)),
    ]

    for linha, (campo, valor) in enumerate(dados, start=1):
        sheet.cell(row=linha, column=1, value=campo)
        sheet.cell(row=linha, column=2, value=valor)

    sheet["A1"].font = Font(bold=True, size=14)
    sheet["A1"].alignment = Alignment(horizontal="center")

    sheet.column_dimensions["A"].width = 35
    sheet.column_dimensions["B"].width = 30

    for row in range(1, sheet.max_row + 1):
        sheet.cell(row=row, column=1).alignment = Alignment(vertical="top")
        sheet.cell(row=row, column=2).alignment = Alignment(vertical="top")

    workbook.save(arquivo)

    return arquivo
