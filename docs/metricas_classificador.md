# Métricas do classificador

Corresponde ao Apêndice C do TCC e ao artigo Davidson, Decker e Silva (no prelo).

**Modelo:** BERTimbau, versão do BERT treinada com textos em português brasileiro (Caseli; Nunes, 2026, p. 450).

**Ajuste:** feito em duas etapas, a partir dos 1.096 comentários anotados manualmente. Na primeira etapa, o conjunto foi complementado pelo corpus [HateBR](https://github.com/franciellevargas/HateBR), com 7.000 comentários do Instagram anotados para discurso ofensivo.

**Avaliação:** em um conjunto de validação com 20% dos dados.

## Etapa 1: violência × neutro ou positivo
Treino com 8.096 exemplos (1.096 do corpus próprio e 7.000 do HateBR) e avaliação com 1.620.

| Classe | Precisão | Recall |
|---|---|---|
| Violência | 0,898 | 0,901 |
| Não violência | 0,899 | 0,897 |
| **F1** | **0,899** | |

## Etapa 2: quatro categorias de violência
Treino com os 573 comentários violentos da anotação manual e avaliação com 115. **F1 ponderado: 0,675.**

| Categoria | Precisão | Recall | F1 | Observação |
|---|---|---|---|---|
| Violência Moral e Psicológica | 0,750 | 0,750 | 0,750 | Tende a absorver comentários de outras categorias |
| Violência Interseccional | 0,696 | 0,696 | 0,696 | Efeito da priorização dessa categoria na anotação |
| Violência Simbólica e de Gênero | 0,581 | 0,667 | 0,621 | Muitas vezes confundida com a Moral e Psicológica |
| Violência Digital Específica | 0,556 | 0,385 | 0,455 | Resultado mais fraco, com poucos exemplos de treino |

## Aplicação ao corpus completo
Dos 3.958 comentários, 1.835 foram classificados como violentos (46,4%) e 2.123 como neutros ou positivos (53,6%).

Entre os violentos, 573 tiveram a classificação definida pela anotação manual e 1.262 pelo modelo.

## Composição do conjunto anotado (1.096 comentários)

| Origem | Comentários |
|---|---|
| Primeira rodada de anotação manual | 565 |
| Anotação assistida: o modelo indicou prováveis casos das categorias menos representadas e as anotadoras confirmaram ou corrigiram | 375 |
| Comentários ainda não categorizados, anotados diretamente | 88 |
| Selecionados por palavras-chave (Violência Interseccional e Engajamento Positivo) | 63 |
| Ajustes finais | 5 |
