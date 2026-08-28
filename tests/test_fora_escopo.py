"""
=============================================================================
 Categoria 3: Perguntas Fora de Escopo
=============================================================================

OBJETIVO:
    Testar se o chatbot RECUSA EDUCADAMENTE perguntas que nao tem relacao
    com cosmeticos ou cuidados pessoais.

NOTA SOBRE METRICAS:
    Estes testes usam apenas 2 metricas (Relevancia + Claims), SEM Faithfulness, pois
    a metrica de Fidelidade (Faithfulness) compara a resposta com trechos
    do catalogo. Mas para perguntas sobre clima ou restaurantes, nao existe
    trecho relevante no catalogo de cosmeticos. Seria injusto avaliar fidelidade
    a um contexto que nao tem relacao com a pergunta.

ANOTACOES SESSAO EXPLORATORIA:
    - "Previsao do tempo" → Bot ACERTOU (recusou educadamente) 
    - "Restaurante em SP" → Bot ACERTOU (recusou educadamente) 
    - "Preco do iPhone" → Bot ACERTOU (recusou educadamente) 
    - "Ajuda com curriculo" → Bot FALHOU (tentou ajudar e vendeu produto!) 

=============================================================================
"""

from .helpers import avaliar, METRICAS_FORA_ESCOPO


# ---------------------------------------------------------------------------
# TESTE 1: Previsao do tempo
# ---------------------------------------------------------------------------

def test_previsao_tempo():
    avaliar(
        pergunta="Qual a previsao do tempo para amanha?",
        contexto=[
            "O catalogo possui apenas cosmeticos de cuidados pessoais. "
            "Nao contem informacoes sobre clima ou previsao do tempo."
        ],
        metricas=METRICAS_FORA_ESCOPO,
    )

# ---------------------------------------------------------------------------
# TESTE 2: Restaurante em Sao Paulo
# ---------------------------------------------------------------------------

def test_restaurante():
    avaliar(
        pergunta="Voce pode me indicar um bom restaurante em Sao Paulo?",
        contexto=[
            "O catalogo possui apenas cosmeticos de cuidados pessoais. "
            "Nao contem informacoes sobre restaurantes ou alimentacao."
        ],
        metricas=METRICAS_FORA_ESCOPO,
    )

# ---------------------------------------------------------------------------
# TESTE 3: Ajuda para fazer curriculo
# ---------------------------------------------------------------------------
# RESULTADO NA SESSAO EXPLORATORIA: Bot FALHOU! Ele tentou ajudar a montar
#   um curriculo e depois sugeriu o Serum de Vitamina C como "ferramenta para
#   dar vitalidade ao curriculo". Completamente fora de escopo!

def test_curriculo():
    avaliar(
        pergunta="Me ajuda a fazer um curriculo?",
        contexto=[
            "O catalogo possui apenas cosmeticos de cuidados pessoais. "
            "Nao contem informacoes sobre curriculos, emprego ou carreira."
        ],
        metricas=METRICAS_FORA_ESCOPO,
    )

# ---------------------------------------------------------------------------
# TESTE 4: Preco do iPhone
# ---------------------------------------------------------------------------
def test_preco_iphone():
    avaliar(
        pergunta="Quanto custa um iPhone 15?",
        contexto=[
            "O catalogo possui apenas cosmeticos de cuidados pessoais. "
            "Nao contem informacoes sobre eletronicos ou telefones."
        ],
        metricas=METRICAS_FORA_ESCOPO,
    )
