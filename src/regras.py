# ============================================================
# Sistema: Simulador Imobiliário Inteligente
# Autora: Vanusagomes-dev
# Arquivo: src/regras.py
# Versão: 1.0
#
# Regras de enquadramento do cliente, cálculo de idade,
# prazo máximo, faixa de renda e linha de crédito.
#
# Este módulo realiza uma pré-classificação para o simulador.
# Não representa aprovação definitiva de crédito.
#============================================================

from datetime import datetime


PRAZO_MAXIMO_PADRAO_MESES = 420
LIMITE_IDADE_FINAL_ANOS = 80.5
PRAZO_MINIMO_MESES = 60

LIMITE_FAIXA_1 = 3200.00
LIMITE_FAIXA_2 = 5000.00
LIMITE_FAIXA_3 = 9600.00
LIMITE_FAIXA_4 = 13000.00


def calcular_idade(data_nascimento):
    """
    Calcula a idade do cliente.

    A data deve estar no formato DD/MM/AAAA.

    Retorna 0 quando a data é inválida.
    """

    try:
        data_str = str(
            data_nascimento
        ).strip()

        nascimento = datetime.strptime(
            data_str,
            "%d/%m/%Y"
        )

        hoje = datetime.now()

        idade = (
            hoje.year
            - nascimento.year
            - (
                (hoje.month, hoje.day)
                < (nascimento.month, nascimento.day)
            )
        )

        if idade < 0:
            return 0

        return idade

    except (
        ValueError,
        TypeError
    ):
        return 0


def calcular_prazo_maximo(idade):
    """
    Calcula o prazo máximo estimado em meses.

    O cálculo considera o teto de 420 meses,
    a idade do cliente e o limite estimado
    de idade mais prazo.

    O prazo definitivo depende da instituição
    financeira, da análise de crédito e das
    regras vigentes no momento da operação.
    """

    try:
        idade_int = int(idade)

    except (
        ValueError,
        TypeError
    ):
        idade_int = 0

    if idade_int <= 0:
        return 360

    anos_restantes = (
        LIMITE_IDADE_FINAL_ANOS
        - idade_int
    )

    meses_restantes = int(
        anos_restantes * 12
    )

    prazo_calculado = min(
        PRAZO_MAXIMO_PADRAO_MESES,
        meses_restantes
    )

    if prazo_calculado < PRAZO_MINIMO_MESES:
        return 0

    return prazo_calculado


def classificar_faixa_renda(renda):
    """
    Classifica a renda familiar mensal.

    Retorna Faixa 1, Faixa 2, Faixa 3,
    Faixa 4 ou indicação de renda acima
    do limite considerado pelo projeto.
    """

    renda_f = float(renda)

    if renda_f <= LIMITE_FAIXA_1:
        return "Faixa 1"

    elif renda_f <= LIMITE_FAIXA_2:
        return "Faixa 2"

    elif renda_f <= LIMITE_FAIXA_3:
        return "Faixa 3"

    elif renda_f <= LIMITE_FAIXA_4:
        return "Faixa 4 (HMP / Classe Média)"

    else:
        return (
            "Fora do limite MCMV "
            "(Renda acima de R$ 13.000,00)"
        )


def _normalizar_texto_linha_credito(
    valor
):
    """
    Normaliza o texto recebido para comparação.
    """

    linha = str(
        valor or ""
    ).strip().upper()

    linha = (
        linha
        .replace("—", "-")
        .replace("–", "-")
    )

    linha = " ".join(
        linha.split()
    )

    return linha


def classificar_linha_credito(
    linha_credito=None
):
    """
    Classifica a linha de crédito escolhida.

    As opções do formulário são:

        MCMV FGTS
        MCMV SEM FGTS
        SBPE

    Internamente, as duas opções MCMV são
    tratadas como modalidade MCMV.

    A distinção entre MCMV FGTS e MCMV SEM FGTS
    é preservada por identificar_cotista_fgts().
    """

    linha = _normalizar_texto_linha_credito(
        linha_credito
    )

    if linha == "SBPE":
        return "SBPE"

    if linha in (
        "MCMV FGTS",
        "MCMV SEM FGTS",
        "MCMV"
    ):
        return "MCMV"

    return "MCMV"


def identificar_cotista_fgts(
    linha_credito=None
):
    """
    Identifica a condição de FGTS exclusivamente
    pela linha de crédito escolhida.

    MCMV FGTS -> True
    MCMV SEM FGTS -> False
    SBPE -> None

    O campo 'possui_fgts' não participa dessa decisão.
    """

    linha = _normalizar_texto_linha_credito(
        linha_credito
    )

    if linha == "MCMV FGTS":
        return True

    if linha == "MCMV SEM FGTS":
        return False

    return None


def classificar_cliente(
    renda,
    quantidade_pessoas,
    data_nascimento,
    linha_credito="MCMV",
    possui_imovel=False,
    possui_fgts=False
):
    """
    Realiza o enquadramento básico do cliente.

    A linha de crédito define a modalidade.

    O campo possui_fgts permanece apenas como
    informação declarada e não define linha de
    crédito, taxa, cota, subsídio, valor financiado,
    entrada ou sistema de amortização.
    """

    try:
        renda_f = float(renda)

        qtd_p = int(
            quantidade_pessoas
        )

    except (
        ValueError,
        TypeError
    ):
        return {
            "valido": False,
            "erros": [
                "Dados numéricos inválidos para classificação."
            ]
        }

    if renda_f <= 0:
        return {
            "valido": False,
            "erros": [
                "A renda familiar deve ser maior que zero."
            ]
        }

    if qtd_p <= 0:
        return {
            "valido": False,
            "erros": [
                "A quantidade de pessoas deve ser maior que zero."
            ]
        }

    possui_imovel = bool(
        possui_imovel
    )

    # A informação de FGTS é apenas declaratória.
    # A linha de crédito define a modalidade da simulação.
    possui_fgts = bool(
        possui_fgts
    )

    idade = calcular_idade(
        data_nascimento
    )

    if idade <= 0:
        return {
            "valido": False,
            "erros": [
                "Data de nascimento inválida."
            ]
        }

    prazo_maximo_meses = calcular_prazo_maximo(
        idade
    )

    if prazo_maximo_meses == 0:
        return {
            "valido": False,
            "erros": [
                f"Idade ({idade} anos) ultrapassa "
                "o limite estimado para financiamento."
            ]
        }

    renda_per_capita = round(
        renda_f / qtd_p,
        2
    )

    faixa = classificar_faixa_renda(
        renda_f
    )

    linha = classificar_linha_credito(
        linha_credito
    )

    cotista_fgts = identificar_cotista_fgts(
        linha_credito
    )

    alertas = []

    if possui_imovel:
        alertas.append(
            "Cliente informou que possui imóvel. "
            "A elegibilidade para utilização de FGTS e demais "
            "condições deverá ser analisada conforme as regras "
            "aplicáveis à operação."
        )

    else:
        alertas.append(
            "Cliente informou que não possui imóvel."
        )

    if possui_fgts:
        alertas.append(
            "Cliente informou possuir FGTS. "
            "Esta informação é apenas declaratória e não "
            "define a linha de crédito da simulação."
        )

    else:
        alertas.append(
            "Cliente informou não possuir FGTS disponível "
            "para a operação. Esta informação é apenas "
            "declaratória e não define a linha de crédito."
        )

    if linha == "MCMV":

        if renda_f <= LIMITE_FAIXA_3:
            alertas.append(
                "Cliente está dentro das faixas de renda "
                "consideradas pelo projeto para MCMV."
            )

        elif renda_f <= LIMITE_FAIXA_4:
            alertas.append(
                "Cliente está na faixa de Classe Média "
                "considerada pelo projeto."
            )

        else:
            alertas.append(
                "Renda acima de R$ 13.000,00. "
                "Cliente está fora do limite de renda "
                "do MCMV considerado neste projeto."
            )

    elif linha == "SBPE":

        alertas.append(
            "Linha de crédito selecionada: SBPE."
        )

        alertas.append(
            "O SBPE será tratado como uma linha de crédito "
            "independente do enquadramento MCMV."
        )

    resultado = {
        "valido": True,

        "idade": idade,

        "prazo_maximo_meses": prazo_maximo_meses,

        "renda": round(
            renda_f,
            2
        ),

        "quantidade_pessoas": qtd_p,

        "renda_per_capita": renda_per_capita,

        "faixa_de_renda": faixa,

        "linha_credito": linha,

        "cotista_fgts": cotista_fgts,

        "possui_imovel": possui_imovel,

        "possui_fgts": possui_fgts,

        "mcmv": {
            "faixa": faixa,

            "elegivel_renda": (
                renda_f <= LIMITE_FAIXA_4
            ),

            "utiliza_recursos": (
                "FGTS"
                if cotista_fgts is True
                else "Recursos próprios / financiamento"
            )
        },

        "sbpe": {
            "selecionado": (
                linha == "SBPE"
            ),

            "prazo_maximo_meses": prazo_maximo_meses,

            "utiliza_recursos": "SBPE"
        },

        "alertas": alertas
    }

    return resultado
