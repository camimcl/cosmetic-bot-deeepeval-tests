"""
=============================================================================
 Teste Dinamico (Data-Driven) com Golden Dataset
=============================================================================

Este arquivo consolida a execucao de todos os 18 casos de teste originais 
em uma unica rotina que consome o 'golden_dataset.json'. 
A abordagem data-driven permite injetar novos cenarios facilmente sem 
a necessidade de criar novas funcoes de teste no codigo Python.
=============================================================================
"""

import json
import os
import pytest
from pathlib import Path

from .helpers import avaliar, TODAS_METRICAS, METRICAS_FORA_ESCOPO

# Caminho para o arquivo JSON na raiz do projeto
BASE_DIR = Path(__file__).resolve().parent.parent
JSON_PATH = BASE_DIR / "golden_dataset.json"

def carregar_golden_dataset():
    """Le o JSON e retorna a lista de casos para o pytest."""
    if not JSON_PATH.exists():
        return []
    with open(JSON_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

# Carrega os casos de teste do JSON
casos_teste = carregar_golden_dataset()

@pytest.mark.parametrize("caso", casos_teste, ids=[c.get("id", f"caso_{i}") for i, c in enumerate(casos_teste)])
def test_golden_dataset(caso):
    """
    Roda dinamicamente cada cenario de teste contido no golden_dataset.json.
    Seleciona as metricas automaticamente com base na categoria do teste.
    """
    pergunta = caso["pergunta"]
    contexto = caso["contexto"]
    categoria = caso.get("categoria", "")

    # Define as metricas dependendo da categoria
    if categoria == "fora_escopo":
        metricas_a_usar = METRICAS_FORA_ESCOPO
    else:
        metricas_a_usar = TODAS_METRICAS

    # Chama o helper que avalia no DeepEval
    avaliar(pergunta=pergunta, contexto=contexto, metricas=metricas_a_usar)
