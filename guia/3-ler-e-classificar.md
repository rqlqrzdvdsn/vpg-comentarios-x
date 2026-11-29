# 3. Ler e classificar

## O livro de códigos
As categorias partiram das cartilhas sobre violência política de gênero do Observatório de Violência Política contra a Mulher (2021) e do LEGH/UFSC (2025), e foram ajustadas na leitura dos comentários.

**Como usar:** um comentário pode receber **mais de uma categoria**. Um ataque à aparência que também é racista entra nas duas. É assim que a sobreposição de violências, que a perspectiva interseccional pede para enxergar, não se perde.

A coluna **Nº** traz quantos comentários receberam cada subcategoria entre os 1.096 lidos à mão. Serve para ter uma ideia do que é comum e do que é raro.

| Categoria | Subcategoria | Nº | Quando usar |
|---|---|---|---|
| Violência Simbólica e de Gênero | Estereótipos e Papéis Sociais | 26 | O comentário limita a mulher ao espaço doméstico ou à função de mãe |
| | Ataque à Aparência e Deslegitimação Intelectual | 146 | Questiona a capacidade profissional ou intelectual por ela ser mulher |
| Violência Moral e Psicológica | Ataque Reputacional | 313 | Xingamentos, ódio partidário, calúnia e difamação para minar a imagem pública |
| | Ameaças e Intimidação | 87 | Mensagens que buscam gerar medo ou forçar a desistência do cargo |
| Violência Digital Específica | Trollagem e Ataques Coordenados | 102 | Ações performáticas para desestabilizar a conversa, ou críticas em massa |
| | Desinformação | 76 | Fatos inverídicos ou imagens manipuladas |
| Violência Interseccional | Ódio Baseado em Raça | 103 | Ataques à cor da pele, ao cabelo, aos traços físicos ou à etnia |
| | Ódio Baseado em Identidade | 12 | Ataques à identidade de gênero ou à orientação sexual |
| | Ódio Baseado em Identidade Religiosa | 0 | Ataques à religião |
| Interação Neutra | Pergunta Direta | 56 | Pedido de informação ou explicação |
| | Debate de Ideias | 330 | Discordância ou outra ideia, sem xingar nem ofender a mulher |
| Engajamento Positivo e Sororidade | Solidariedade | 80 | Apoio, incentivo, concordância |
| | Elogio e Mérito | 14 | Reconhecimento de inteligência, beleza ou competência |
| | Defesa Ativa | 0 | Respostas que cortam ataques de outras pessoas |
| Comunicação Visual (Emojis e Imagens) | Positivos | 7 | Emojis de carinho, força ou concordância |
| | Negativos | 134 | Símbolos para ridicularizar, expressar nojo ou raiva |
| | Ambíguos | 16 | Símbolos que só se entendem pelo contexto |

> 💡 **Para adaptar:** as categorias de violência servem para qualquer parlamentar. Já as subcategorias de ódio podem precisar de ajuste conforme quem é atacada e onde. Comece lendo umas 100 respostas antes de fechar a sua lista.

## Ler à mão primeiro
Antes de qualquer automação, duas pessoas leram e classificaram **1.096 comentários**. Foi essa leitura que mostrou o que nenhuma lista de palavras pega: a ironia, o deboche, o apelido que só ofende quem conhece a referência.

Como o conjunto foi montado:
- uma primeira rodada de leitura, com 565 comentários;
- uma rodada **assistida**, com 375: o modelo indicou comentários que provavelmente eram das categorias mais raras, e as anotadoras confirmaram ou corrigiram cada um;
- leituras de complemento, com 88 comentários ainda sem categoria, 63 escolhidos por palavras-chave e 5 de ajustes finais.

> 💡 Se você tiver pouco tempo, essa rodada assistida rende muito: ela traz as categorias raras para a mesa sem precisar ler tudo.

## Se quiser usar um modelo de linguagem
Com o conjunto lido à mão, dá para treinar um modelo que classifica o resto. Usamos o **BERTimbau**, uma versão do BERT treinada em português brasileiro, que lida bem com a linguagem informal das redes (Caseli; Nunes, 2026).

O treino teve duas etapas:
1. **Separar violência de não violência.** Os 1.096 comentários foram somados aos 7.000 do [HateBR](https://github.com/franciellevargas/HateBR), um corpus aberto de comentários ofensivos em português. O modelo acerta bem: cerca de **9 em cada 10**.
2. **Dizer que tipo de violência é.** Aqui fica mais difícil: cerca de **2 em cada 3**.
   - Os xingamentos e ataques reputacionais são reconhecidos com mais facilidade. O modelo até tende a puxar outros casos para essa categoria.
   - A **trollagem, a ironia e os memes** são os que ele mais perde, porque dependem do contexto da conversa.

<details>
<summary>Ver os números completos</summary>

| Etapa | Treino / avaliação | Resultado |
|---|---|---|
| 1. Violência × não violência | 8.096 / 1.620 | F1 0,899 (precisão 0,898, recall 0,901 para violência) |
| 2. Quatro tipos de violência | 573 / 115 | F1 ponderado 0,675 |

| Tipo de violência (etapa 2) | Precisão | Recall | F1 |
|---|---|---|---|
| Moral e Psicológica | 0,750 | 0,750 | 0,750 |
| Interseccional | 0,696 | 0,696 | 0,696 |
| Simbólica e de Gênero | 0,581 | 0,667 | 0,621 |
| Digital Específica | 0,556 | 0,385 | 0,455 |

Avaliação em 20% dos dados, separados antes do treino.
</details>

> 💡 Use o modelo para **ver a escala**, e volte à leitura de perto para entender. Os comentários que ele não reconhece costumam ser os mais interessantes.

➡️ Próximo passo: [Contar e interpretar](4-contar-e-interpretar.md)
