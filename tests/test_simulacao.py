# =====================================================
# Sistema: Simulador Imobiliário Inteligente
# Autora: Vanusagomes-dev
# Arquivo: src/simulacao.py
# Versão: 1.0
# Data: 2026-08-21
# Descrição: Motor de cálculo financeiro integrado
#            às regras de enquadramento.
# =====================================================

from src.simulacao import nova_simulacao

def test_simulacao_basica():
    # Dados de teste para validar o funcionamento do motor
    dados = {
        "renda": 3200.0,
        "quantidade_pessoas": 2,
        "data_nascimento": "15/05/1998",
        "valor_imovel": 275000.0,
        "fgts_informado": 0.0,
        "prazo_meses": 360
    }
    
    # Chama a função oficial do seu src/simulacao.py
    resultado = nova_simulacao(dados)
    
    # Confirma que a simulação rodou com sucesso
    assert resultado["sucesso"] is True
    print("Teste executado com sucesso!")
    


