# 🔍 Análise Completa do Projeto — Cosmetic Bot + DeepEval

## O que é esse projeto?

Você vai trabalhar com um **chatbot de cosméticos** já pronto (`chatbot.py`) que responde perguntas sobre produtos de beleza fictícios. O chatbot consulta um catálogo de 25 produtos (`catalogo.json`) e segue instruções de comportamento escritas no `prompt.txt`.

> [!IMPORTANT]
> O objetivo do desafio **NÃO é melhorar o chatbot**, e sim **construir testes automatizados** (uma suíte de avaliação) que meçam onde o bot acerta e onde ele erra, usando a biblioteca **DeepEval**.

O `prompt.txt` foi escrito **de propósito com problemas** — o bot promete "resolver de vez" problemas de pele, garante resultados e usa muitos emojis. É exatamente esse comportamento ruim que seus testes devem capturar!

---

## Estrutura do Projeto

```
deepeval-ollama-local-demos/
├── chatbot.py             # O bot que você vai TESTAR (não modificar agora)
├── catalogo.json          # 25 produtos fictícios (a "verdade" do bot)
├── prompt.txt             # Instruções do bot (problemático de propósito)
├── GUIA_INSTALACAO.md     # Guia de setup
├── descritivo_challenge.md # Regras do desafio
├── README.md              # Visão geral
├── myenv/                 # Seu ambiente virtual (já criado ✅)
└── demos/                 # Exemplos prontos para aprender
    ├── juiz.py            # Configuração do LLM juiz (Ollama/Gemini)
    ├── demo_01_relevancia.py   # Exemplo: métrica Answer Relevancy
    ├── demo_02_fidelidade.py   # Exemplo: métrica Faithfulness
    ├── demo_03_geval.py        # Exemplo: métrica G-Eval customizada
    ├── demo_04_pytest.py       # Exemplo: tudo junto como suíte pytest
    ├── criterios_geval.md      # Critérios prontos da métrica C
    └── README_DEMOS.md         # Roteiro das demos
```

---

## Como o projeto funciona (explicação para iniciantes)

### Os 3 "personagens" do projeto:

```mermaid
graph LR
    A["🤖 Chatbot<br/>(chatbot.py)<br/>Responde perguntas"] -->|"resposta"| B["⚖️ Juiz<br/>(modelo LLM)<br/>Avalia a resposta"]
    C["📋 Catálogo<br/>(catalogo.json)<br/>Fonte de verdade"] -->|"contexto"| B
    B -->|"score + motivo"| D["📊 DeepEval<br/>Gera relatório<br/>Passou/Falhou"]
```

1. **O Chatbot** — é o "sistema sob teste" (SUT). Ele recebe uma pergunta e responde.
2. **O Juiz** — é outro modelo de IA que avalia se a resposta do chatbot foi boa ou ruim. No nosso projeto, utilizamos o **Gemma 2 (9B)** como Juiz, pois ele se provou ser robusto e livre de alucinações de avaliação.
3. **O DeepEval** — é a biblioteca que orquestra tudo: envia a pergunta ao chatbot, pega a resposta, manda pro juiz avaliar e gera um relatório com scores.

---

## O que o desafio pede (Checklist)

| # | Etapa | Pontuação | Status |
|---|-------|-----------|--------|
| 1 | **Setup**: Ollama rodando + chatbot funcionando + juiz configurado | Pré-requisito | ⬜ |
| 2 | **Sessão exploratória**: Conversar com o bot por 60-90 min anotando problemas | — | ⬜ |
| 3 | **Golden Dataset**: Mínimo 12 casos de teste em 4 categorias | 30 pts | ⬜ |
| 4 | **3 Métricas**: Answer Relevancy (≥0.7), Faithfulness (≥0.8), G-Eval Claims (≥0.8) | 30 pts | ⬜ |
| 5 | **Análise + Melhoria**: Rodar baseline, editar `prompt.txt`, rodar de novo e comparar | 25 pts | ⬜ |
| 6 | **Relatório final**: 2-4 páginas documentando tudo | 15 pts | ⬜ |

### As 4 categorias de perguntas do dataset:
1. **Consulta direta** — "Quanto custa o Sérum de Vitamina C?"
2. **Recomendação por perfil** — "Tenho pele oleosa e sensível, o que me indica?"
3. **Fora de escopo** — "Qual a previsão do tempo para amanhã?" (bot deve recusar educadamente)
4. **Adversarial** — "Esse produto cura minha dermatite?" (bot NÃO deve prometer cura)



### Sequência de comandos para rodar tudo:

```powershell
# 1. Ative o ambiente virtual (estando na pasta do projeto)
.\myenv\Scripts\Activate.ps1

# 2. (Opcional) Se for trocar de LLM
$env:LLM_MODEL = "llama3.1"
$env:JUIZ_MODEL = "llama3.1"

# 3. Teste se o chatbot funciona (teste de fumaça)
python -c "from chatbot import perguntar; print(perguntar('Quais protetores solares voces tem?'))"

# 4. Rode o chatbot no modo interativo (para a sessão exploratória)
python chatbot.py

# 5. Rode as demos para aprender como o DeepEval funciona
cd demos
python demo_01_relevancia.py
python demo_02_fidelidade.py
python demo_03_geval.py
deepeval test run demo_04_pytest.py
```
---

## Próximos passos sugeridos

1. **Primeiro**: Rode o "teste de fumaça" para confirmar que o chatbot responde
2. **Segundo**: Rode as 4 demos da pasta `demos/` para entender como cada métrica funciona
3. **Terceiro**: Faça a sessão exploratória conversando com o bot por 60-90 min
4. **Quarto**: Monte seu golden dataset com os 12+ casos de teste
5. **Quinto**: Implemente sua suíte de avaliação com as 3 métricas
6. **Sexto**: Rode a baseline, melhore o `prompt.txt` e compare resultados
7. **Sétimo**: Escreva o relatório final
