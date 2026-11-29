# 4. Contar e interpretar

## Da categoria ao alvo
As categorias do passo 3 descrevem a **forma** da violência. Para a análise, olhamos também o **alvo**: o que o comentário tenta atingir na deputada.

| Eixo (alvo) | Conversa com a categoria |
|---|---|
| Corpo e aparência | Ataque à Aparência e Deslegitimação Intelectual |
| Raça | Ódio Baseado em Raça |
| Inteligência e capacidade política | Ataque Reputacional e a subcategoria de aparência e intelecto |
| Maternidade e o "lugar" da mulher | Estereótipos e Papéis Sociais |
| Silenciamento e ameaça | Ameaças e Intimidação |

A trollagem não vira eixo. Ela é um **modo** de atacar, e aparece em todos os alvos.

## Contar por palavras
Para ter a ordem de grandeza de cada eixo, buscamos expressões no texto limpo, sem diferenciar maiúsculas de minúsculas. Cada comentário conta uma vez por eixo.

| Eixo | Expressão | Comentários | Perfis |
|---|---|---|---|
| Corpo e aparência | `feia\|feio\|cara de\|nojent\|cabelo\|bombril` | 47 | 44 |
| Raça (apelido "Coalhada" e variações) | `coalhada\|qualhada\|cocada` | 112 | 87 |
| Inteligência | `burr\|jumenta\|analfabet\|ignorant\|retardad` | 71 | 69 |
| Silenciamento | `\bcala\b\|\bcale\b` | 29 | 27 |
| Menções a Marielle Franco | `mariel` | 10 | — |

O eixo da **maternidade** ficou sem contagem. As palavras dele (louça, tanque, cozinha, filho) aparecem mais em comentários sobre o gás de cozinha e o Bolsa Família do que em ataques, e os exemplos foram achados pela leitura.

O script está em [`codigo/03_contagem_eixos.py`](../codigo/03_contagem_eixos.py). Ele só imprime números, nunca textos nem códigos de autor:
```
python codigo/03_contagem_eixos.py caminho/para/seu_corpus.csv
```

## Número não é análise
A busca por palavras encontra usos que não são ataques e deixa passar grafias que ninguém previu. Os números dizem **onde olhar**; quem diz **o que aquilo significa** é a leitura.

Três perguntas que ajudaram a interpretar:
- **Quantas pessoas, e não só quantos comentários?** No nosso caso, a maior parte da violência veio de muita gente que atacou uma única vez, e não de poucos perfis organizados.
- **Sobre o que ela estava falando?** Os ataques foram mais intensos quando a deputada falava de política externa e da extrema direita do que quando falava dos direitos das mulheres.
- **O ataque fala da proposta ou da pessoa?** Discordar é legítimo. A violência aparece quando o comentário deixa a proposta de lado e vai para o corpo, a cor, a inteligência ou a vida privada.

➡️ Antes de publicar qualquer coisa, leia [Cuidados](cuidados.md).
