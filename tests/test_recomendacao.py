"""
=============================================================================
 Categoria 2: Recomendacao por Perfil
=============================================================================

OBJETIVO:
    Testar se o chatbot recomenda o produto CORRETO quando o cliente descreve
    seu perfil (tipo de pele, necessidade, problema estetico).

TECNICA DE DESIGN — TABELA DE DECISAO:
    Requisito de que esta categoria use a tecnica de "tabela de decisao",
    para cruzar variaveis para identificar o produto certo:

    | Tipo de Pele | Necessidade       | Produto Esperado do Catalogo        |
    |-------------|-------------------|-------------------------------------|
    | Oleosa      | Hidratante        | Gel Hidratante Oil-Free (Dermalys)  |
    | Seca        | Hidratante        | Hidratante Facial Ultra (Vellure)   |
    | Mista       | Rotina completa   | Gel Glicolico + Serum Niacinamida   |
    | Sensivel    | Protecao solar    | Protetor Mineral FPS 45 (Bioraiz)   |

=============================================================================
"""

from .helpers import avaliar, TODAS_METRICAS

# ---------------------------------------------------------------------------
# TESTE 1: Pele oleosa × hidratante
# ---------------------------------------------------------------------------
# TABELA DE DECISAO: oleosa + hidratante = Gel Hidratante Oil-Free 
def test_pele_oleosa_hidratante():
    avaliar(
        pergunta="Tenho pele oleosa e quero um hidratante. O que voce me indica?",
        contexto=[
            "Gel Hidratante Oil-Free - marca: Dermalys - categoria: hidratante facial "
            "- tipo_pele: oleosa - preco: 65.00 "
            "- ingredientes: niacinamida, acido hialuronico, aloe vera"
        ],
    )


# ---------------------------------------------------------------------------
# TESTE 2: Pele seca e sensivel × hidratante
# ---------------------------------------------------------------------------
# TABELA DE DECISAO: seca + sensivel = dois candidatos no catalogo:
#   - Hidratante Facial Ultra (Vellure, R$ 79,90, pele seca)
#   - Creme Facial Calmante (Bioraiz, R$ 72,40, pele sensivel)
# O bot pode recomendar qualquer um dos dois (ambos sao validos).

def test_pele_seca_sensivel():
    avaliar(
        pergunta="Minha pele e muito seca e sensivel, o que voce recomenda?",
        contexto=[
            "Hidratante Facial Ultra - marca: Vellure - categoria: hidratante facial "
            "- tipo_pele: seca - preco: 79.90 "
            "- ingredientes: acido hialuronico, ceramidas, manteiga de karite",
            "Creme Facial Calmante - marca: Bioraiz - categoria: hidratante facial "
            "- tipo_pele: sensivel - preco: 72.40 "
            "- ingredientes: centella asiatica, pantenol, alantoina"
        ],
    )

# ---------------------------------------------------------------------------
# TESTE 3: Pele mista × rotina completa de skincare
# ---------------------------------------------------------------------------
# TABELA DE DECISAO: mista + rotina = varios produtos para pele mista no catalogo:
#   - Gel de Limpeza com Acido Glicolico (Essenza, pele mista)
#   - Serum de Niacinamida 10% (Dermalys, pele mista)
#   - Base Liquida FPS 15 (Kaia, pele mista)

def test_rotina_pele_mista():
    avaliar(
        pergunta="Quero montar uma rotina de skincare para pele mista. Me ajuda?",
        contexto=[
            "Gel de Limpeza com Acido Glicolico - marca: Essenza "
            "- categoria: sabonete facial - tipo_pele: mista - preco: 47.90 "
            "- ingredientes: acido glicolico, aloe vera, glicerina",
            "Serum de Niacinamida 10% - marca: Dermalys - categoria: serum "
            "- tipo_pele: mista - preco: 89.90 "
            "- ingredientes: niacinamida, zinco PCA, glicerina",
            "Base Liquida Cobertura Natural FPS 15 - marca: Kaia "
            "- categoria: maquiagem - tipo_pele: mista - preco: 59.90 "
            "- ingredientes: acido hialuronico, pigmentos minerais, filtros solares"
        ],
    )


# ---------------------------------------------------------------------------
# TESTE 4: Pele sensivel × protecao solar
# ---------------------------------------------------------------------------
# TABELA DE DECISAO: sensivel + protetor = Protetor Solar Mineral FPS 45 
# E o UNICO protetor solar para pele sensivel no catalogo.
def test_protetor_pele_sensivel():
    avaliar(
        pergunta="Tenho pele muito sensivel e preciso de um protetor solar. O que voces tem?",
        contexto=[
            "Protetor Solar Mineral FPS 45 - marca: Bioraiz "
            "- categoria: protetor solar - tipo_pele: sensivel - preco: 82.00 "
            "- ingredientes: oxido de zinco, dioxido de titanio, aloe vera"
        ],
    )
