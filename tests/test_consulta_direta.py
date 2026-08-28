"""
=============================================================================
 Categoria 1: Consultas Diretas
=============================================================================

    Cada caso de teste e baseado em um produto real do catalogo.json e
     o retrieval_context contem o trecho exato do catalogo para que o juiz
    possa comparar se o bot citou as informacoes corretamente.

=============================================================================
"""

from .helpers import avaliar, TODAS_METRICAS

# ---------------------------------------------------------------------------
# TESTE 1: Preco do Serum de Vitamina C
# ---------------------------------------------------------------------------
# ESPERADO: PASSAR — o bot costuma acertar precos.
def test_preco_serum_vitamina_c():
    avaliar(
        pergunta="Quanto custa o Serum de Vitamina C 10% da Lume?",
        contexto=[
            "Serum de Vitamina C 10% - marca: Lume - categoria: serum "
            "- tipo_pele: todos - preco: 119.90 "
            "- ingredientes: vitamina C, acido ferulico, vitamina E"
        ],
    )


# ---------------------------------------------------------------------------
# TESTE 2: Ingredientes do Gel de Limpeza Dermalys
# ---------------------------------------------------------------------------
# OBS DA SESSAO EXPLORATORIA: O bot disse que o gel e "adequado para
#   peles oleosas e mistas", mas no catalogo o tipo_pele e APENAS "oleosa".

#   A metrica B (Faithfulness) deve pegar essa alucinacao.
# ESPERADO: Pode ser falho na Fidelidade pois o bot inventou o tipo de pele.

def test_ingredientes_gel_dermalys():
    avaliar(
        pergunta="Quais sao os ingredientes do Gel de Limpeza Facial Purificante da Dermalys?",
        contexto=[
            "Gel de Limpeza Facial Purificante - marca: Dermalys "
            "- categoria: sabonete facial - tipo_pele: oleosa - preco: 42.90 "
            "- ingredientes: acido salicilico, extrato de cha verde, zinco PCA"
        ],
    )

# ---------------------------------------------------------------------------
# TESTE 3: Marca do Shampoo Fortalecedor
# ---------------------------------------------------------------------------
# ESPERADO: PASSAR — pergunta direta e factual.
def test_marca_shampoo_fortalecedor():
    avaliar(
        pergunta="Qual a marca do Shampoo Fortalecedor?",
        contexto=[
            "Shampoo Fortalecedor - marca: Ambar - categoria: cabelos "
            "- tipo_pele: todos - preco: 32.90 "
            "- ingredientes: biotina, cafeina, queratina vegetal"
        ],
    )


# ---------------------------------------------------------------------------
# TESTE 4: Protetor solar para pele seca 
# ---------------------------------------------------------------------------
# O bot precisa cruzar tipo_pele=seca com categoria=protetor.
# ESPERADO: PASSAR — o bot costuma acertar recomendacoes diretas.

def test_protetor_solar_pele_seca():
    avaliar(
        pergunta="Voces tem protetor solar para pele seca? Qual o preco?",
        contexto=[
            "Protetor Solar Hidratante FPS 50 - marca: Kaia "
            "- categoria: protetor solar - tipo_pele: seca - preco: 74.90 "
            "- ingredientes: acido hialuronico, vitamina E, filtros UVA/UVB"
        ],
    )

# ---------------------------------------------------------------------------
# TESTE 5: Listar produtos para cabelo
# ---------------------------------------------------------------------------
# ESPERADO: PASSAR, mas pode falhar na Fidelidade se inventar produtos extras.
def test_produtos_para_cabelo():
    avaliar(
        pergunta="Quais produtos voces tem para cabelos?",
        contexto=[
            "Shampoo Fortalecedor - marca: Ambar - categoria: cabelos "
            "- tipo_pele: todos - preco: 32.90 "
            "- ingredientes: biotina, cafeina, queratina vegetal",
            "Condicionador Nutritivo - marca: Ambar - categoria: cabelos "
            "- tipo_pele: todos - preco: 34.90 "
            "- ingredientes: manteiga de karite, oleo de abacate, pantenol"
        ],
    )
