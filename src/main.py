# ============================================================
# Sistema: Simulador Imobiliário Inteligente
# Arquivo: main.py
# Versão: 1.0
# Autora: Vanusagomes-dev
# Descrição: Fluxo de cadastro com validações e simulação
#============================================================

from datetime import datetime
import re

from src.banco import (
    criar_tabelas,
    inserir_cliente,
    inserir_simulacao,
)
from src.gera_excel import criar_planilha_excel
from src.gera_pdf import criar_relatorio_pdf
from src.simulacao import nova_simulacao


def validar_cpf(cpf):
    cpf = "".join(
        c for c in str(cpf)
        if c.isdigit()
    )

    if len(cpf) != 11 or cpf == cpf[0] * 11:
        return False

    for i in range(9, 11):
        soma = sum(
            int(cpf[num]) * ((i + 1) - num)
            for num in range(i)
        )

        digito = ((soma * 10) % 11) % 10

        if digito != int(cpf[i]):
            return False

    return True


def validar_data_nascimento(data):
    try:
        nascimento = datetime.strptime(
            data.strip(),
            "%d/%m/%Y",
        )

        hoje = datetime.now()

        if nascimento > hoje:
            return False

        idade = (
            hoje.year
            - nascimento.year
            - (
                (hoje.month, hoje.day)
                < (nascimento.month, nascimento.day)
            )
        )

        return 18 <= idade <= 100

    except ValueError:
        return False


def validar_telefone(telefone):
    numeros = "".join(
        c for c in str(telefone)
        if c.isdigit()
    )

    if len(numeros) not in (10, 11):
        return False

    ddd = int(numeros[:2])

    if not 11 <= ddd <= 99:
        return False

    if numeros == numeros[0] * len(numeros):
        return False

    if len(numeros) == 11 and numeros[2] != "9":
        return False

    return True


def validar_email(email):
    email = str(email).strip()

    padrao = (
        r"^[A-Za-z0-9]"
        r"[A-Za-z0-9._%+-]{0,63}"
        r"@"
        r"[A-Za-z0-9]"
        r"(?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?"
        r"(?:\.[A-Za-z0-9]"
        r"(?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?)+$"
    )

    if len(email) > 254:
        return False

    if not re.fullmatch(padrao, email):
        return False

    local, dominio = email.rsplit("@", 1)

    if ".." in local or ".." in dominio:
        return False

    return True


def ler_valor_brasileiro(prompt):
    while True:
        valor = input(prompt).strip()

        if not valor:
            continue

        valor = (
            valor
            .replace("R$", "")
            .strip()
            .replace(".", "")
            .replace(",", ".")
        )

        try:
            numero = float(valor)

            if numero > 0:
                return numero

        except ValueError:
            pass


def coletar_dados_passo_a_passo():
    print("\n=== INICIANDO CADASTRO COM VALIDAÇÃO EM CADEIA ===")

    # Dados pessoais
    while True:
        nome = input("Nome completo: ").strip()

        if len(nome) >= 3:
            break

    while True:
        cpf_input = input("CPF: ").strip()

        if validar_cpf(cpf_input):
            break

    while True:
        data_nasc = input("Data de nascimento: ").strip()

        if validar_data_nascimento(data_nasc):
            break

    while True:
        telefone = input("Telefone: ").strip()

        if validar_telefone(telefone):
            break

    while True:
        email = input("E-mail: ").strip()

        if validar_email(email):
            break

    while True:
        estado_civil = input("Estado civil: ").strip()

        if estado_civil:
            break

    # Dados financeiros
    renda = ler_valor_brasileiro(
        "Renda familiar (R$): "
    )

    valor_imovel = ler_valor_brasileiro(
        "Valor do imóvel (R$): "
    )

    while True:
        try:
            quantidade_pessoas = int(
                input("Quantidade de pessoas: ")
            )

            if quantidade_pessoas > 0:
                break

        except ValueError:
            pass

    renda_per_capita = renda / quantidade_pessoas

    # Linha de crédito
    while True:
        print("\nLinha de crédito:")
        print("1 - Minha Casa Minha Vida — FGTS")
        print("2 - Minha Casa Minha Vida — sem FGTS")
        print("3 - SBPE")

        opcao_linha = input(
            "Escolha a linha de crédito (1/2/3): "
        ).strip()

        if opcao_linha == "1":
            linha_credito = "MCMV FGTS"
            break

        elif opcao_linha == "2":
            linha_credito = "MCMV SEM FGTS"
            break

        elif opcao_linha == "3":
            linha_credito = "SBPE"
            break

    # FGTS é informação declarada e não define a modalidade.
    while True:
        fgts_resposta = input(
            "Possui 3 anos de FGTS? (S/N): "
        ).strip().lower()

        if fgts_resposta in ("s", "n"):
            break

    possui_fgts = fgts_resposta == "s"
    fgts = 0.0

    # Localização padrão
    estado = "SP"
    cidade = "São Paulo"

    return {
        "nome": nome,
        "cpf": cpf_input,
        "renda": renda,
        "renda_per_capita": renda_per_capita,
        "valor_imovel": valor_imovel,
        "data_nascimento": data_nasc,
        "telefone": telefone,
        "email": email,
        "estado_civil": estado_civil,
        "quantidade_pessoas": quantidade_pessoas,
        "linha_credito": linha_credito,
        "possui_fgts": possui_fgts,
        "fgts_informado": fgts,
        "estado": estado,
        "cidade": cidade,
        "prazo_obra_meses": 0,
    }


def executar_sistema():
    criar_tabelas()

    dados_cliente = coletar_dados_passo_a_passo()

    resultado = nova_simulacao(dados_cliente)

    if not resultado.get("sucesso"):
        print("Ocorreu um erro no sistema.")

        erros = resultado.get("erros", [])

        if erros:
            for erro in erros:
                print(f"- {erro}")

        return

    print("\nSimulação processada com sucesso.")

    fin = resultado.get(
        "financiamento",
        {},
    )

    enq = resultado.get(
        "enquadramento",
        {},
    )

    # Cadastro do cliente
    cliente_id = inserir_cliente(
        nome=dados_cliente["nome"],
        data_nascimento=dados_cliente["data_nascimento"],
        renda=dados_cliente["renda"],
        telefone=dados_cliente["telefone"],
        email=dados_cliente["email"],
        estado_civil=dados_cliente["estado_civil"],
        cpf=dados_cliente["cpf"],
        observacoes=None,
    )

    print(
        f"\nCliente cadastrado com sucesso.\n"
        f"Número do cliente: {cliente_id}"
    )

    # Registro da simulação
    simulacao_id = inserir_simulacao(
        cliente_id=cliente_id,
        data_simulacao=datetime.now().strftime(
            "%d/%m/%Y %H:%M:%S"
        ),
        data_nascimento=dados_cliente["data_nascimento"],
        renda=dados_cliente["renda"],
        quantidade_pessoas=dados_cliente["quantidade_pessoas"],
        valor_imovel=dados_cliente["valor_imovel"],
        valor_entrada=fin.get(
            "entrada_estimada",
            0.0,
        ),
        possui_fgts=dados_cliente["possui_fgts"],
        prazo_obra_meses=fin.get(
            "prazo_obra_meses",
            0,
        ),
        prazo_meses=fin.get(
            "prazo_meses",
            360,
        ),
        modalidade=fin.get(
            "linha_credito",
            dados_cliente.get(
                "linha_credito",
                "MCMV",
            ),
        ),
        valor_financiamento=fin.get(
            "valor_estimado_financiamento",
            0.0,
        ),
        valor_parcela=fin.get(
            "parcela_estimada",
            0.0,
        ),
        subsidio_estimado=fin.get(
            "subsidio_estimado",
            0.0,
        ),
        observacoes=None,
    )

    # Dados do cliente retornados pela simulação
    cliente_resultado = resultado.get(
        "cliente",
        {},
    )

    renda_familiar_res = cliente_resultado.get(
        "renda_familiar",
        0,
    )

    renda_per_capita_res = cliente_resultado.get(
        "renda_per_capita",
        0,
    )

    faixa_de_renda = cliente_resultado.get(
        "faixa_de_renda",
        "",
    )

    # Tratamento da faixa de renda
    if (
        "Fora" in faixa_de_renda
        or renda_familiar_res > 13000
    ):
        faixa_de_renda = "R2V"

    # Dados do financiamento
    valor_financiamento = fin.get(
        "valor_estimado_financiamento",
        0.0,
    )

    parcela_estimada = fin.get(
        "parcela_estimada",
        0.0,
    )

    subsidio_estimado = fin.get(
        "subsidio_estimado",
        0.0,
    )

    sistema_amortizacao = fin.get(
        "sistema_amortizacao",
        "PRICE",
    )

    taxa_juros = fin.get(
        "taxa_juros_nominal",
        fin.get(
            "taxa_juros",
            0.0,
        ),
    )

    linha_credito_resultado = fin.get(
        "linha_credito",
        dados_cliente.get(
            "linha_credito",
            "MCMV",
        ),
    )

    # Resultado da simulação
    print("\n" + "=" * 30)
    print(" RESULTADO DA SIMULAÇÃO ")
    print("=" * 30)

    print(
        f"Renda familiar: "
        f"R$ {renda_familiar_res:,.2f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )

    print(
        f"Renda per capita: "
        f"R$ {renda_per_capita_res:,.2f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )

    print(f"Faixa de renda: {faixa_de_renda}")
    print(f"Linha de crédito: {linha_credito_resultado}")
    print("-" * 30)

    print(
        f"Valor Financiamento: "
        f"R$ {valor_financiamento:,.2f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )

    print(
        f"Subsídio Estimado: "
        f"R$ {subsidio_estimado:,.2f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )

    print(
        f"Parcela Estimada: "
        f"R$ {parcela_estimada:,.2f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )

    print(f"Taxa de Juros: {taxa_juros}% a.a.")
    print(f"Sistema de Amortização: {sistema_amortizacao}")
    print("=" * 30)


if __name__ == "__main__":
    executar_sistema()

    