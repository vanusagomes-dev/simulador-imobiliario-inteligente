#============================================================
#  Sistema: Simulador Imobiliário Inteligente
# Autora: Vanusagomes-dev
# Arquivo: src/app.py
# Versão: 1.0
#============================================================

import os
import sys
from datetime import datetime

from flask import (
    Flask,
    jsonify,
    render_template,
    request,
)


CAMINHO_SRC = os.path.abspath(
    os.path.dirname(__file__)
)

CAMINHO_PROJETO = os.path.abspath(
    os.path.join(
        CAMINHO_SRC,
        ".."
    )
)

if CAMINHO_PROJETO not in sys.path:
    sys.path.insert(
        0,
        CAMINHO_PROJETO
    )

if CAMINHO_SRC not in sys.path:
    sys.path.insert(
        0,
        CAMINHO_SRC
    )


from src.simulacao import nova_simulacao

from src.banco import (
    inserir_cliente,
    inserir_simulacao,
)

from src.gera_excel import criar_planilha_excel
from src.gera_pdf import criar_relatorio_pdf


app = Flask(
    __name__,
    template_folder=os.path.join(
        CAMINHO_SRC,
        "templates"
    ),
    static_folder=os.path.join(
        CAMINHO_SRC,
        "static"
    ),
)


# Chave secreta aleatória para assinatura das sessões Flask.
# Usa SECRET_KEY do ambiente quando configurada; caso contrário,
# gera uma nova chave a cada inicialização do servidor.
app.secret_key = os.environ.get("SECRET_KEY") or os.urandom(32)


PASTA_REPORTS = os.path.join(
    CAMINHO_PROJETO,
    "reports"
)

PASTA_PDF = os.path.join(
    PASTA_REPORTS,
    "pdf"
)

PASTA_EXCEL = os.path.join(
    PASTA_REPORTS,
    "excel"
)

os.makedirs(
    PASTA_PDF,
    exist_ok=True
)

os.makedirs(
    PASTA_EXCEL,
    exist_ok=True
)


def converter_float(
    valor,
    padrao=0.0
):
    """
    Converte um valor para float.
    """

    try:
        if valor is None or valor == "":
            return float(padrao)

        if isinstance(
            valor,
            str
        ):
            valor = (
                valor
                .replace("R$", "")
                .strip()
            )

            if "," in valor:
                valor = (
                    valor
                    .replace(".", "")
                    .replace(",", ".")
                )

        return float(valor)

    except (
        ValueError,
        TypeError
    ):
        return float(padrao)


def converter_int(
    valor,
    padrao=0
):
    """
    Converte um valor para inteiro.
    """

    try:
        return int(valor)

    except (
        ValueError,
        TypeError
    ):
        return int(padrao)


def converter_bool(
    valor
):
    """
    Converte valores enviados pelo frontend
    para booleano.
    """

    if isinstance(
        valor,
        bool
    ):
        return valor

    if valor is None:
        return False

    valor = str(
        valor
    ).strip().lower()

    return valor in {
        "sim",
        "s",
        "true",
        "1",
        "yes",
    }


def obter_json():
    """
    Recupera o JSON enviado pelo frontend.
    """

    dados = request.get_json(
        silent=True
    )

    if not isinstance(
        dados,
        dict
    ):
        return None

    return dados


def normalizar_linha_credito_api(
    valor
):
    """
    Valida a linha de crédito recebida pelo frontend.

    As opções oficiais do formulário são:
    MCMV FGTS, MCMV SEM FGTS e SBPE.
    """

    linha = str(
        valor or ""
    ).strip().upper()

    if linha == "MCMV FGTS":
        return "MCMV FGTS"

    if linha == "MCMV SEM FGTS":
        return "MCMV SEM FGTS"

    if linha == "SBPE":
        return "SBPE"

    return None


@app.route(
    "/",
    methods=["GET"]
)
def home():
    """
    Exibe o formulário principal.
    """

    return render_template(
        "index.html"
    )


@app.route(
    "/simular",
    methods=["GET"]
)
def testar_api():
    """
    Verifica se a API está funcionando.
    """

    return jsonify({
        "sucesso": True,

        "mensagem": (
            "API do Simulador Imobiliário "
            "Inteligente funcionando."
        ),

        "versao": "1.0",
    })


@app.route(
    "/simular",
    methods=["POST"]
)
def simular():
    """
    Recebe os dados do navegador e executa a simulação.
    """

    dados = obter_json()

    if dados is None:
        return jsonify({
            "sucesso": False,

            "erros": [
                "A requisição deve enviar dados em formato JSON."
            ],

        }), 400

    dados["nome"] = str(
        dados.get(
            "nome",
            ""
        )
    ).strip()

    dados["cpf"] = str(
        dados.get(
            "cpf",
            ""
        )
    ).strip()

    dados["email"] = str(
        dados.get(
            "email",
            ""
        )
    ).strip()

    dados["telefone"] = str(
        dados.get(
            "telefone",
            ""
        )
    ).strip()

    dados["data_nascimento"] = str(
        dados.get(
            "data_nascimento",
            ""
        )
    ).strip()

    dados["renda"] = converter_float(
        dados.get(
            "renda",
            0
        )
    )

    dados["valor_imovel"] = converter_float(
        dados.get(
            "valor_imovel",
            0
        )
    )

    dados["quantidade_pessoas"] = max(
        1,
        converter_int(
            dados.get(
                "quantidade_pessoas",
                1
            ),
            1
        )
    )

    dados["fgts_informado"] = max(
        0.0,
        converter_float(
            dados.get(
                "fgts_informado",
                0
            )
        )
    )

    dados["possui_imovel"] = converter_bool(
        dados.get(
            "possui_imovel",
            False
        )
    )

    dados["possui_fgts"] = converter_bool(
        dados.get(
            "possui_fgts",
            False
        )
    )

    linha_credito_original = dados.get(
        "linha_credito",
        ""
    )

    linha_credito_normalizada = (
        normalizar_linha_credito_api(
            linha_credito_original
        )
    )

    if linha_credito_normalizada is None:
        return jsonify({
            "sucesso": False,

            "erros": [
                "Linha de crédito inválida. "
                "Escolha MCMV FGTS, MCMV sem FGTS ou SBPE."
            ],

        }), 400

    dados["linha_credito"] = (
        linha_credito_normalizada
    )

    dados["sistema_amortizacao"] = str(
        dados.get(
            "sistema_amortizacao",
            "SAC"
        )
    ).upper().strip()

    erros = []

    if not dados["nome"]:
        erros.append(
            "O nome do cliente é obrigatório."
        )

    if not dados["data_nascimento"]:
        erros.append(
            "A data de nascimento é obrigatória."
        )

    if dados["renda"] <= 0:
        erros.append(
            "A renda familiar deve ser maior que zero."
        )

    if dados["valor_imovel"] <= 0:
        erros.append(
            "O valor do imóvel deve ser maior que zero."
        )

    if dados["quantidade_pessoas"] <= 0:
        erros.append(
            "A quantidade de pessoas deve ser maior que zero."
        )

    if dados["linha_credito"] not in (
        "MCMV FGTS",
        "MCMV SEM FGTS",
        "SBPE",
    ):
        erros.append(
            "Linha de crédito inválida."
        )

    if dados["sistema_amortizacao"] not in (
        "SAC",
        "PRICE"
    ):
        erros.append(
            "Sistema de amortização inválido."
        )

    if erros:
        return jsonify({
            "sucesso": False,
            "erros": erros,
        }), 400

    dados["data_simulacao"] = (
        datetime.now().strftime(
            "%d/%m/%Y %H:%M:%S"
        )
    )

    try:
        resultado = nova_simulacao(
            dados
        )

    except Exception as erro:
        app.logger.exception(
            "Erro ao executar nova_simulacao()."
        )

        return jsonify({
            "sucesso": False,

            "erros": [
                "Erro interno ao executar o motor de simulação."
            ],

            "detalhes": str(erro),

        }), 500

    if not isinstance(
        resultado,
        dict
    ):
        return jsonify({
            "sucesso": False,

            "erros": [
                "O motor retornou uma resposta inválida."
            ],

        }), 500

    if not resultado.get(
        "sucesso",
        False
    ):
        erros_motor = resultado.get(
            "erros",
            [
                "Não foi possível realizar a simulação."
            ]
        )

        if not isinstance(
            erros_motor,
            list
        ):
            erros_motor = [
                str(erros_motor)
            ]

        return jsonify({
            "sucesso": False,
            "erros": erros_motor,
        }), 400

    cliente = resultado.get(
        "cliente",
        {}
    )

    financiamento = resultado.get(
        "financiamento",
        {}
    )

    enquadramento = resultado.get(
        "enquadramento",
        {}
    )

    cotista_fgts = financiamento.get(
        "cotista_fgts",
        enquadramento.get(
            "cotista_fgts",
            False
        )
    )

    possui_fgts_para_armazenamento = (
        True
        if cotista_fgts is True
        else False
    )

    try:
        cliente_id = inserir_cliente(
            nome=cliente.get(
                "nome",
                dados["nome"]
            ),

            data_nascimento=dados.get(
                "data_nascimento"
            ),

            renda=cliente.get(
                "renda_familiar",
                dados["renda"]
            ),

            telefone=dados.get(
                "telefone"
            ),

            email=dados.get(
                "email"
            ),

            estado_civil=dados.get(
                "estado_civil"
            ),

            cpf=dados.get(
                "cpf"
            ),

            observacoes=dados.get(
                "observacoes"
            ),

            renda_per_capita=cliente.get(
                "renda_per_capita"
            ),

            quantidade_pessoas=cliente.get(
                "quantidade_pessoas",
                dados["quantidade_pessoas"]
            ),

            possui_fgts=possui_fgts_para_armazenamento,

            cidade=dados.get(
                "cidade",
                "São Paulo"
            ),

            estado=dados.get(
                "estado",
                "SP"
            )
        )

    except Exception as erro:
        app.logger.exception(
            "Erro ao inserir cliente."
        )

        return jsonify({
            "sucesso": False,

            "erros": [
                "A simulação foi calculada, "
                "mas não foi possível salvar o cliente."
            ],

            "detalhes": str(erro),

        }), 500

    try:
        simulacao_id = inserir_simulacao(
            cliente_id=cliente_id,

            data_simulacao=dados[
                "data_simulacao"
            ],

            data_nascimento=dados.get(
                "data_nascimento"
            ),

            renda=cliente.get(
                "renda_familiar",
                dados["renda"]
            ),

            quantidade_pessoas=cliente.get(
                "quantidade_pessoas",
                dados["quantidade_pessoas"]
            ),

            valor_imovel=dados.get(
                "valor_imovel",
                0
            ),

            valor_entrada=financiamento.get(
                "entrada_estimada",
                0
            ),

            possui_fgts=possui_fgts_para_armazenamento,

            prazo_obra_meses=dados.get(
                "prazo_obra_meses",
                0
            ),

            prazo_meses=financiamento.get(
                "prazo_meses",
                0
            ),

            modalidade=(
                enquadramento.get(
                    "modalidade",
                    financiamento.get(
                        "linha_credito",
                        dados["linha_credito"]
                    )
                )
            ),

            valor_financiamento=financiamento.get(
                "valor_estimado_financiamento",
                0
            ),

            valor_parcela=financiamento.get(
                "parcela_estimada",
                0
            ),

            subsidio_estimado=financiamento.get(
                "subsidio_estimado",
                0
            ),

            observacoes=dados.get(
                "observacoes",
                ""
            ),

            renda_per_capita=cliente.get(
                "renda_per_capita"
            ),

            taxa_juros=financiamento.get(
                "taxa_juros",
                financiamento.get(
                    "taxa_juros_nominal",
                    0
                )
            ),

            cidade=dados.get(
                "cidade",
                "São Paulo"
            ),

            estado=dados.get(
                "estado",
                "SP"
            )
        )

    except Exception as erro:
        app.logger.exception(
            "Erro ao inserir simulação."
        )

        return jsonify({
            "sucesso": False,

            "erros": [
                "O cliente foi salvo, "
                "mas não foi possível salvar a simulação."
            ],

            "cliente_id": cliente_id,

            "detalhes": str(erro),

        }), 500

    resultado["cliente_id"] = cliente_id
    resultado["id_simulacao"] = simulacao_id

    arquivos = {}

    try:
        caminho_excel = criar_planilha_excel(
            resultado
        )

        if caminho_excel:
            caminho_excel = str(
                caminho_excel
            )

            arquivos["excel"] = caminho_excel

    except Exception:
        app.logger.exception(
            "Erro ao gerar Excel."
        )

        arquivos["excel"] = None

        resultado.setdefault(
            "avisos",
            []
        ).append(
            "A simulação foi concluída, "
            "mas o Excel não pôde ser gerado."
        )

    try:
        caminho_pdf = criar_relatorio_pdf(
            resultado
        )

        if caminho_pdf:
            caminho_pdf = str(
                caminho_pdf
            )

            arquivos["pdf"] = caminho_pdf

    except Exception:
        app.logger.exception(
            "Erro ao gerar PDF."
        )

        arquivos["pdf"] = None

        resultado.setdefault(
            "avisos",
            []
        ).append(
            "A simulação foi concluída, "
            "mas o PDF não pôde ser gerado."
        )

    resultado["arquivos"] = arquivos

    resultado["api"] = {
        "versao": "1.0",

        "linha_credito": dados.get(
            "linha_credito",
            ""
        ),

        "sistema_amortizacao": dados.get(
            "sistema_amortizacao",
            "SAC"
        ),

        "possui_imovel": dados.get(
            "possui_imovel",
            False
        ),

        "possui_fgts": dados.get(
            "possui_fgts",
            False
        ),
    }

    return jsonify(
        resultado
    ), 200


@app.errorhandler(404)
def erro_404(erro):
    return jsonify({
        "sucesso": False,
        "erros": [
            "Página ou rota não encontrada."
        ],
    }), 404


@app.errorhandler(500)
def erro_500(erro):
    app.logger.exception(
        "Erro interno do servidor."
    )

    return jsonify({
        "sucesso": False,
        "erros": [
            "Erro interno do servidor."
        ],
    }), 500


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True,
    )
    