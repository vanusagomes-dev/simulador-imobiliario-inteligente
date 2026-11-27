
# ===============================================================
# Sistema: Simulador Imobiliário Inteligente
# Autora: Vanusagomes-dev
# Arquivo: src/simulacao.py
# Versão: 1.0
#
# Descrição:
# Motor central da simulação imobiliária.
#
# Integra:
# - regras.py
# - Minha Casa, Minha Vida
# - FGTS
# - SBPE
# - SAC
# - PRICE
# - prazo conforme idade
# - capacidade de pagamento
# - quota máxima de financiamento
# - entrada
# - taxa nominal e efetiva
# - indexador
#
# Cenário principal do projeto:
# - imóvel novo
# - lançamento / em construção
# - São Paulo / SP
#
# IMPORTANTE:
# Este sistema realiza uma simulação.
# Não representa aprovação definitiva de crédito.
# ===============================================================

from math import pow

from src.regras import (
    classificar_cliente,
    identificar_cotista_fgts as identificar_cotista_fgts_regra,
)


# ===============================================================
# CONSTANTES
# ===============================================================

LIMITE_COMPROMETIMENTO = 0.30

PRAZO_PADRAO_MESES = 360

PRAZO_MAXIMO_MESES = 420

TAXA_SBPE_PADRAO = 10.49

INDEXADOR_PADRAO = "TR"

SISTEMAS_VALIDOS = {
    "SAC",
    "PRICE",
}


# ===============================================================
# CONVERSÃO DE VALORES
# ===============================================================

def converter_float(valor, padrao=0.0):
    """
    Converte valores monetários para float.

    Aceita formatos como:

        5000
        5000.00
        5.000,00
        R$ 5.000,00
    """

    try:

        if valor is None or valor == "":
            return float(padrao)

        if isinstance(valor, str):

            texto = (
                valor
                .replace("R$", "")
                .strip()
            )

            if "," in texto:

                texto = (
                    texto
                    .replace(".", "")
                    .replace(",", ".")
                )

            return float(texto)

        return float(valor)

    except (ValueError, TypeError):

        return float(padrao)


# ===============================================================
# CONVERSÃO DE INTEIRO
# ===============================================================

def converter_int(valor, padrao=0):
    """
    Converte um valor para inteiro com segurança.
    """

    try:

        return int(valor)

    except (ValueError, TypeError):

        return int(padrao)


# ===============================================================
# NORMALIZAÇÃO DA DATA
# ===============================================================

def normalizar_data(data_str):
    """
    Converte:

        AAAA-MM-DD

    para:

        DD/MM/AAAA
    """

    if not data_str:
        return ""

    data_limpa = str(
        data_str
    ).strip()

    if "-" in data_limpa:

        partes = data_limpa.split("-")

        if (
            len(partes) == 3
            and len(partes[0]) == 4
            and len(partes[1]) == 2
            and len(partes[2]) == 2
        ):

            return (
                f"{partes[2]}/"
                f"{partes[1]}/"
                f"{partes[0]}"
            )

    return data_limpa


# ===============================================================
# NORMALIZAÇÃO DE BOOLEANOS
# ===============================================================

def normalizar_bool(valor):
    """
    Converte valores comuns para booleano.
    """

    if isinstance(valor, bool):

        return valor

    if valor is None:

        return False

    texto = (
        str(valor)
        .strip()
        .lower()
    )

    return texto in {
        "sim",
        "s",
        "true",
        "1",
        "yes",
        "y",
    }


# ===============================================================
# NORMALIZAÇÃO DO TIPO DE IMÓVEL
# ===============================================================

def normalizar_tipo_imovel(valor):
    """
    Normaliza o tipo de imóvel para o padrão exclusivo do projeto
    (focado em imóveis novos, em construção e lançamentos).
    """

    tipo = str(
        valor or "novo"
    ).strip().lower()

    tipos_novos = {
        "novo",
        "imovel novo",
        "imóvel novo",
        "lancamento",
        "lançamento",
        "em construcao",
        "em construção",
        "na planta",
    }

    if tipo in tipos_novos:

        return "novo"

    return "novo"

# ===============================================================
# SISTEMA DE AMORTIZAÇÃO
# ===============================================================

def normalizar_sistema_amortizacao(valor):
    """
    Garante que somente SAC ou PRICE sejam aceitos.
    """

    sistema = str(
        valor or "SAC"
    ).strip().upper()

    if sistema in SISTEMAS_VALIDOS:

        return sistema

    return "SAC"


# ===============================================================
# NORMALIZAÇÃO DA LINHA DE CRÉDITO
# ===============================================================

def normalizar_linha_credito(valor):
    """
    Normaliza a linha de crédito recebida pelo formulário.

    A interface pode enviar:

        MCMV FGTS
        MCMV SEM FGTS
        Minha Casa Minha Vida — FGTS
        Minha Casa Minha Vida — sem FGTS
        Minha Casa, Minha Vida — FGTS
        Minha Casa, Minha Vida — sem FGTS
        SBPE

    Internamente, o motor trabalha somente com:

        MCMV
        SBPE
    """

    linha = str(
        valor or "MCMV"
    ).strip().upper()

    linha = (
        linha
        .replace("—", "-")
        .replace("–", "-")
    )

    linha = " ".join(
        linha.split()
    )

    if linha == "SBPE":

        return "SBPE"

    valores_mcmv = {
        "MCMV",
        "MCMV FGTS",
        "MCMV - FGTS",
        "MCMV SEM FGTS",
        "MCMV - SEM FGTS",
        "MINHA CASA MINHA VIDA",
        "MINHA CASA MINHA VIDA FGTS",
        "MINHA CASA MINHA VIDA - FGTS",
        "MINHA CASA MINHA VIDA SEM FGTS",
        "MINHA CASA MINHA VIDA - SEM FGTS",
        "MINHA CASA, MINHA VIDA",
        "MINHA CASA, MINHA VIDA FGTS",
        "MINHA CASA, MINHA VIDA - FGTS",
        "MINHA CASA, MINHA VIDA SEM FGTS",
        "MINHA CASA, MINHA VIDA - SEM FGTS",
    }

    if linha in valores_mcmv:

        return "MCMV"

    return "MCMV"


# ===============================================================
# IDENTIFICAÇÃO DA VARIAÇÃO MCMV
# ===============================================================

def identificar_cotista_fgts(linha_credito):
    """
    Identifica a regra de cotista FGTS exclusivamente pela
    Linha de Crédito.
    """

    return identificar_cotista_fgts_regra(
        linha_credito
    )


# ===============================================================
# TAXA MENSAL EQUIVALENTE
# ===============================================================

def calcular_taxa_mensal(taxa_anual):
    """
    Converte taxa anual para taxa mensal equivalente.
    """

    taxa_anual_decimal = (
        taxa_anual / 100
    )

    return (
        pow(
            1 + taxa_anual_decimal,
            1 / 12,
        )
        - 1
    )


# ===============================================================
# TAXA EFETIVA ANUAL
# ===============================================================

def calcular_taxa_efetiva_anual(taxa_nominal):
    """
    Calcula a taxa efetiva anual equivalente.
    """

    taxa_mensal = (
        taxa_nominal / 100 / 12
    )

    taxa_efetiva = (
        pow(
            1 + taxa_mensal,
            12,
        )
        - 1
    ) * 100

    return round(
        taxa_efetiva,
        4,
    )


# ===============================================================
# TAXA MCMV
# ===============================================================

def determinar_taxa_mcmv(
    renda,
    cotista_fgts=False,
    regiao="SP",
):
    """
    Determina a taxa nominal anual de referência do MCMV
    para São Paulo / Sudeste.
    """

    renda = converter_float(
        renda
    )

    cotista = normalizar_bool(
        cotista_fgts
    )

    if renda <= 2160:

        return (
            4.25
            if cotista
            else 4.75
        )

    if renda <= 2850:

        return (
            4.50
            if cotista
            else 5.00
        )

    if renda <= 3200:

        return (
            4.75
            if cotista
            else 5.25
        )

    if renda <= 3500:

        return (
            5.00
            if cotista
            else 5.50
        )

    if renda <= 4000:

        return (
            5.50
            if cotista
            else 6.00
        )

    if renda <= 5000:

        return (
            6.50
            if cotista
            else 7.00
        )

    if renda <= 9600:

        return (
            7.66
            if cotista
            else 8.16
        )

    return 10.00


# ===============================================================
# TAXA GERAL DA OPERAÇÃO
# ===============================================================

def determinar_taxa(
    linha_credito,
    renda,
    cotista_fgts,
    regiao,
    dados,
):
    """
    Retorna taxa nominal, taxa efetiva e descrição da linha.
    """

    linha = normalizar_linha_credito(
        linha_credito
    )

    if linha == "SBPE":

        taxa_nominal = converter_float(
            dados.get(
                "taxa_juros_sbpe",
                TAXA_SBPE_PADRAO,
            ),
            TAXA_SBPE_PADRAO,
        )

        return {
            "taxa_nominal": round(
                taxa_nominal,
                4,
            ),
            "taxa_efetiva": calcular_taxa_efetiva_anual(
                taxa_nominal
            ),
            "descricao": "SBPE",
        }

    taxa_nominal = determinar_taxa_mcmv(
        renda=renda,
        cotista_fgts=cotista_fgts,
        regiao=regiao,
    )

    return {
        "taxa_nominal": round(
            taxa_nominal,
            4,
        ),
        "taxa_efetiva": calcular_taxa_efetiva_anual(
            taxa_nominal
        ),
        "descricao": "Minha Casa, Minha Vida",
    }


# ===============================================================
# QUOTA MÁXIMA DE FINANCIAMENTO
# ===============================================================

def determinar_quota_maxima(
    linha_credito,
    sistema_amortizacao,
    renda,
    estado,
    dados,
):
    """
    Determina a quota máxima de financiamento da operação.
    """

    linha = normalizar_linha_credito(
        linha_credito
    )

    sistema = normalizar_sistema_amortizacao(
        sistema_amortizacao
    )

    tipo_imovel = normalizar_tipo_imovel(
        dados.get(
            "tipo_imovel",
            "novo",
        )
    )

    estado = str(
        estado or "SP"
    ).upper().strip()

    if tipo_imovel == "novo":

        if linha == "MCMV":

            if sistema == "SAC":

                quota = 90.0

            else:

                quota = 80.0

        else:

            if sistema == "SAC":

                quota = 80.0

            else:

                quota = 70.0

    else:

        if linha == "MCMV":

            quota = 80.0

        else:

            if sistema == "SAC":

                quota = 80.0

            else:

                quota = 70.0

    quota = max(
        0.0,
        min(
            quota,
            100.0,
        ),
    )

    return round(
        quota,
        2,
    )


# ===============================================================
# FATOR DE RENDA DO SUBSÍDIO (TABELA OFICIAL CAIXA / MCMV - SP)
# ===============================================================

def calcular_fator_renda_subsidio(
    renda
):
    """
    Calcula o subsídio habitacional do Minha Casa, Minha Vida
    para São Paulo capital / região Sudeste com base na matriz
    vigente da Caixa Econômica Federal.
    """

    renda = converter_float(
        renda,
        0,
    )

    if renda <= 0 or renda > 4400.0:
        return 0.0

    if renda <= 2400.0:
        return round(max(0.0, 55000.0 - ((renda - 1500.0) / (2400.0 - 1500.0)) * 10000.0), 2)
    elif renda <= 3000.0:
        return round(max(0.0, 45000.0 - ((renda - 2400.0) / (3000.0 - 2400.0)) * 20000.0), 2)
    elif renda <= 4000.0:
        return round(max(0.0, 25000.0 - ((renda - 3000.0) / (4000.0 - 3000.0)) * 20000.0), 2)
    elif renda <= 4400.0:
        return round(max(0.0, 5000.0 - ((renda - 4000.0) / (4400.0 - 4000.0)) * 5000.0), 2)

    return 0.0


# ===============================================================
# SUBSÍDIO ESTIMADO MCMV
# ===============================================================

def calcular_subsidio_estimado_mcmv(
    renda,
    linha_credito,
    estado,
):
    """
    Calcula automaticamente o componente de desconto por renda
    com correção rigorosa de limites oficiais e elegibilidade.
    """

    linha = normalizar_linha_credito(
        linha_credito
    )

    renda = converter_float(
        renda,
        0,
    )

    estado = str(
        estado or "SP"
    ).upper().strip()

    if linha != "MCMV":
        return 0.0

    if estado != "SP":
        return 0.0

    if renda <= 0 or renda > 4400.0:
        return 0.0

    subsidio = calcular_fator_renda_subsidio(
        renda
    )

    return round(
        max(
            0.0,
            min(
                subsidio,
                55000.0,
            ),
        ),
        2,
    )


# ===============================================================
# SUBSÍDIO INFORMADO
# ===============================================================

def obter_subsidio_informado(
    linha_credito,
    dados,
):
    """
    Calcula o subsídio automaticamente com base nos dados fornecidos.
    """

    return calcular_subsidio_estimado_mcmv(
        renda=dados.get(
            "renda",
            0,
        ),
        linha_credito=linha_credito,
        estado=dados.get(
            "estado",
            "SP",
        ),
    )


# ===============================================================
# CÁLCULO PRICE
# ===============================================================

def calcular_parcela_price(
    valor_financiado,
    taxa_mensal,
    prazo_meses,
):
    """
    Calcula a prestação matemática da PRICE.
    """

    if valor_financiado <= 0:
        return 0.0

    if prazo_meses <= 0:
        return 0.0

    if taxa_mensal <= 0:

        return round(
            valor_financiado / prazo_meses,
            2,
        )

    fator = pow(
        1 + taxa_mensal,
        prazo_meses,
    )

    parcela = (
        valor_financiado
        * taxa_mensal
        * fator
        /
        (
            fator - 1
        )
    )

    return round(
        parcela,
        2,
    )


# ===============================================================
# CÁLCULO SAC
# ===============================================================

def calcular_parcela_sac(
    valor_financiado,
    taxa_mensal,
    prazo_meses,
):
    """
    Calcula a primeira parcela estimada do SAC.
    """

    if valor_financiado <= 0:
        return 0.0

    if prazo_meses <= 0:
        return 0.0

    amortizacao = (
        valor_financiado
        / prazo_meses
    )

    juros = (
        valor_financiado
        * taxa_mensal
    )

    return round(
        amortizacao + juros,
        2,
    )


# ===============================================================
# VALOR FINANCIÁVEL - PRICE
# ===============================================================

def calcular_valor_financiavel_price(
    parcela_maxima,
    taxa_mensal,
    prazo_meses,
):
    """
    Calcula o valor presente máximo da PRICE.
    """

    if parcela_maxima <= 0:
        return 0.0

    if prazo_meses <= 0:
        return 0.0

    if taxa_mensal <= 0:

        return (
            parcela_maxima
            * prazo_meses
        )

    fator = pow(
        1 + taxa_mensal,
        prazo_meses,
    )

    valor = (
        parcela_maxima
        *
        (
            fator - 1
        )
        /
        (
            taxa_mensal * fator
        )
    )

    return max(
        0.0,
        valor,
    )


# ===============================================================
# VALOR FINANCIÁVEL - SAC
# ===============================================================

def calcular_valor_financiavel_sac(
    parcela_maxima,
    taxa_mensal,
    prazo_meses,
):
    """
    Calcula o valor máximo financiável no SAC.
    """

    if parcela_maxima <= 0:
        return 0.0

    if prazo_meses <= 0:
        return 0.0

    coeficiente = (
        1 / prazo_meses
    ) + taxa_mensal

    if coeficiente <= 0:
        return 0.0

    valor = (
        parcela_maxima
        / coeficiente
    )

    return max(
        0.0,
        valor,
    )


# ===============================================================
# PRAZO
# ===============================================================

def determinar_prazo(
    idade,
    dados,
    prazo_maximo_regras,
):
    """
    Determina o prazo final da simulação.
    """

    prazo_regras = converter_int(
        prazo_maximo_regras,
        PRAZO_PADRAO_MESES,
    )

    prazo_regras = min(
        prazo_regras,
        PRAZO_MAXIMO_MESES,
    )

    if prazo_regras <= 0:
        return 0

    prazo_solicitado = converter_int(
        dados.get(
            "prazo_meses",
            0,
        ),
        0,
    )

    if prazo_solicitado > 0:

        return min(
            prazo_solicitado,
            prazo_regras,
        )

    return prazo_regras


# ===============================================================
# NOVA SIMULAÇÃO
# ===============================================================

def nova_simulacao(dados):
    """
    Executa a simulação completa.
    """

    if not isinstance(dados, dict):

        return {
            "sucesso": False,
            "erros": [
                "Os dados da simulação devem estar em formato válido."
            ],
        }

    renda = converter_float(
        dados.get(
            "renda",
            0,
        ),
        0,
    )

    quantidade_pessoas = max(
        1,
        converter_int(
            dados.get(
                "quantidade_pessoas",
                1,
            ),
            1,
        ),
    )

    valor_imovel = converter_float(
        dados.get(
            "valor_imovel",
            0,
        ),
        0,
    )

    fgts_informado = max(
        0.0,
        converter_float(
            dados.get(
                "fgts_informado",
                0,
            ),
            0,
        ),
    )

    nome_cliente = str(
        dados.get(
            "nome",
            "Cliente",
        )
    ).strip()

    cpf_cliente = str(
        dados.get(
            "cpf",
            "",
        )
    ).strip()

    data_nascimento = normalizar_data(
        dados.get(
            "data_nascimento",
            "",
        )
    )

    possui_imovel = normalizar_bool(
        dados.get(
            "possui_imovel",
            False,
        )
    )

    possui_fgts = normalizar_bool(
        dados.get(
            "possui_fgts",
            False,
        )
    )

    linha_credito_informada = str(
        dados.get(
            "linha_credito",
            "MCMV",
        )
    ).strip()

    linha_credito = normalizar_linha_credito(
        linha_credito_informada
    )

    sistema_amortizacao = (
        normalizar_sistema_amortizacao(
            dados.get(
                "sistema_amortizacao",
                "SAC",
            )
        )
    )

    tipo_imovel = normalizar_tipo_imovel(
        dados.get(
            "tipo_imovel",
            "novo",
        )
    )

    erros = []

    if renda <= 0:

        erros.append(
            "A renda familiar deve ser maior que zero."
        )

    if quantidade_pessoas <= 0:

        erros.append(
            "A quantidade de pessoas deve ser maior que zero."
        )

    if valor_imovel <= 0:

        erros.append(
            "O valor do imóvel deve ser maior que zero."
        )

    if not data_nascimento:

        erros.append(
            "A data de nascimento deve ser informada."
        )

    if erros:

        return {
            "sucesso": False,
            "erros": erros,
        }

    enquadramento = classificar_cliente(
        renda=renda,
        quantidade_pessoas=quantidade_pessoas,
        data_nascimento=data_nascimento,
        linha_credito=linha_credito,
        possui_imovel=possui_imovel,
        possui_fgts=False,
    )

    if not enquadramento.get(
        "valido",
        False,
    ):

        erros_regras = enquadramento.get(
            "erros",
            [
                "Cliente não enquadrado."
            ],
        )

        if not isinstance(
            erros_regras,
            list
        ):

            erros_regras = [
                str(erros_regras)
            ]

        return {
            "sucesso": False,
            "erros": erros_regras,
        }

    idade = enquadramento.get(
        "idade",
        0,
    )

    prazo_maximo_regras = enquadramento.get(
        "prazo_maximo_meses",
        0,
    )

    prazo_meses = determinar_prazo(
        idade=idade,
        dados=dados,
        prazo_maximo_regras=prazo_maximo_regras,
    )

    if prazo_meses <= 0:

        return {
            "sucesso": False,
            "erros": [
                "Não foi possível determinar um prazo válido."
            ],
        }

    estado = str(
        dados.get(
            "estado",
            "SP",
        )
    ).upper().strip()

    regiao = "SP"

    cotista_fgts = identificar_cotista_fgts(
        linha_credito_informada
    )

    taxa_info = determinar_taxa(
        linha_credito=linha_credito,
        renda=renda,
        cotista_fgts=cotista_fgts,
        regiao=regiao,
        dados=dados,
    )

    taxa_nominal = taxa_info[
        "taxa_nominal"
    ]

    taxa_efetiva = taxa_info[
        "taxa_efetiva"
    ]

    taxa_mensal = calcular_taxa_mensal(
        taxa_nominal
    )

    indexador = str(
        dados.get(
            "indexador",
            INDEXADOR_PADRAO,
        )
    ).upper().strip()

    subsidio_estimado = obter_subsidio_informado(
        linha_credito=linha_credito,
        dados={
            **dados,
            "renda": renda,
            "estado": estado,
        },
    )

    fgts_utilizado = 0.0

    limite_comprometimento = converter_float(
        dados.get(
            "limite_comprometimento",
            LIMITE_COMPROMETIMENTO,
        ),
        LIMITE_COMPROMETIMENTO,
    )

    if (
        limite_comprometimento <= 0
        or limite_comprometimento > 1
    ):

        limite_comprometimento = (
            LIMITE_COMPROMETIMENTO
        )

    parcela_maxima = (
        renda
        * limite_comprometimento
    )

    if sistema_amortizacao == "SAC":

        capacidade_renda = (
            calcular_valor_financiavel_sac(
                parcela_maxima=parcela_maxima,
                taxa_mensal=taxa_mensal,
                prazo_meses=prazo_meses,
            )
        )

    else:

        capacidade_renda = (
            calcular_valor_financiavel_price(
                parcela_maxima=parcela_maxima,
                taxa_mensal=taxa_mensal,
                prazo_meses=prazo_meses,
            )
        )

    capacidade_renda = round(
        max(
            0.0,
            capacidade_renda,
        ),
        2,
    )

    quota_maxima_percentual = (
        determinar_quota_maxima(
            linha_credito=linha_credito,
            sistema_amortizacao=sistema_amortizacao,
            renda=renda,
            estado=estado,
            dados={
                **dados,
                "tipo_imovel": tipo_imovel,
            },
        )
    )

    capacidade_quota = (
        valor_imovel
        * (
            quota_maxima_percentual
            / 100
        )
    )

    capacidade_quota = round(
        max(
            0.0,
            capacidade_quota,
        ),
        2,
    )

    valor_a_financiar = max(
        0.0,
        (
            valor_imovel
            - subsidio_estimado
        ),
    )

    valor_financiamento = min(
        capacidade_renda,
        capacidade_quota,
        valor_a_financiar,
    )

    valor_financiamento = round(
        max(
            0.0,
            valor_financiamento,
        ),
        2,
    )

    if sistema_amortizacao == "SAC":

        parcela_estimada = calcular_parcela_sac(
            valor_financiado=valor_financiamento,
            taxa_mensal=taxa_mensal,
            prazo_meses=prazo_meses,
        )

    else:

        parcela_estimada = calcular_parcela_price(
            valor_financiado=valor_financiamento,
            taxa_mensal=taxa_mensal,
            prazo_meses=prazo_meses,
        )

    entrada_estimada = max(
        0.0,
        (
            valor_imovel
            - valor_financiamento
            - subsidio_estimado
        ),
    )

    entrada_estimada = round(
        entrada_estimada,
        2,
    )

    cota_estimada = round(
        quota_maxima_percentual,
        2,
    )

    if renda > 0:

        comprometimento = (
            parcela_estimada
            / renda
        ) * 100

    else:

        comprometimento = 0.0

    comprometimento = round(
        comprometimento,
        2,
    )

    apto_por_renda = (
        comprometimento
        <= (
            limite_comprometimento * 100
        )
    )

    recursos_suficientes = (
        (
            valor_financiamento
            + subsidio_estimado
        )
        >= valor_imovel - 0.01
    )

    quota_respeitada = (
        cota_estimada
        <= quota_maxima_percentual + 0.01
    )

    apto_credito = (
        apto_por_renda
        and quota_respeitada
        and valor_financiamento > 0
    )

    cliente_resultado = {
        "nome": nome_cliente,
        "cpf": cpf_cliente,
        "data_nascimento": data_nascimento,
        "idade": idade,
        "renda_familiar": round(
            renda,
            2,
        ),
        "renda_per_capita": round(
            renda / quantidade_pessoas,
            2,
        ),
        "quantidade_pessoas": (
            quantidade_pessoas
        ),
        "faixa_de_renda": enquadramento.get(
            "faixa_de_renda",
            "Não informado",
        ),
        "possui_imovel": (
            possui_imovel
        ),
        "possui_fgts": (
            possui_fgts
        ),
    }

    enquadramento_resultado = {
        **enquadramento,
        "linha_credito": (
            linha_credito
        ),
        "modalidade": (
            taxa_info["descricao"]
        ),
        "tipo_imovel": (
            tipo_imovel
        ),
        "possui_imovel": (
            possui_imovel
        ),
        "possui_fgts": (
            possui_fgts
        ),
        "cotista_fgts": (
            cotista_fgts
        ),
        "uso_fgts_estimado": (
            False
        ),
    }

    financiamento_resultado = {
        "valor_imovel": round(
            valor_imovel,
            2,
        ),
        "valor_estimado_financiamento": (
            valor_financiamento
        ),
        "cota_estimada_percentual": (
            cota_estimada
        ),
        "quota_maxima_percentual": (
            quota_maxima_percentual
        ),
        "capacidade_renda": (
            capacidade_renda
        ),
        "capacidade_quota": (
            capacidade_quota
        ),
        "taxa_juros_nominal": round(
            taxa_nominal,
            4,
        ),
        "taxa_juros_efetiva": round(
            taxa_efetiva,
            4,
        ),
        "taxa_juros": round(
            taxa_nominal,
            4,
        ),
        "indexador": (
            indexador
        ),
        "sistema_amortizacao": (
            sistema_amortizacao
        ),
        "tipo_imovel": (
            tipo_imovel
        ),
        "prazo_meses": (
            prazo_meses
        ),
        "prazo_anos": round(
            prazo_meses / 12,
            1,
        ),
        "parcela_estimada": (
            parcela_estimada
        ),
        "parcela_maxima_por_renda": round(
            parcela_maxima,
            2,
        ),
        "comprometimento_atual": (
            comprometimento
        ),
        "limite_comprometimento": round(
            limite_comprometimento * 100,
            2,
        ),
        "subsidio_estimado": (
            subsidio_estimado
        ),
        "fgts_informado": round(
            fgts_informado,
            2,
        ),
        "fgts_utilizado_estimado": round(
            fgts_utilizado,
            2,
        ),
        "entrada_estimada": (
            entrada_estimada
        ),
        "linha_credito": (
            linha_credito
        ),
        "modalidade": (
            taxa_info["descricao"]
        ),
        "cotista_fgts": (
            cotista_fgts
        ),
        "apto_credito": (
            apto_credito
        ),
        "apto_por_renda": (
            apto_por_renda
        ),
        "quota_respeitada": (
            quota_respeitada
        ),
        "recursos_suficientes": (
            recursos_suficientes
        ),
    }

    return {
        "sucesso": True,
        "nome": nome_cliente,
        "cpf": cpf_cliente,
        "data_nascimento": data_nascimento,
        "cliente": cliente_resultado,
        "enquadramento": enquadramento_resultado,
        "financiamento": financiamento_resultado,
    }