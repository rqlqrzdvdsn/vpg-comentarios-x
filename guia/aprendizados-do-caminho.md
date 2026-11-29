# Aprendizados do caminho

O que a gente descobriu fazendo, e que pode poupar tempo a quem vem depois.

## As aspas que sumiam
Na primeira versão do corpus, os comentários com aspas desapareceram sem nenhum aviso. A leitura do CSV pulava as linhas que não conseguia interpretar (`on_bad_lines='skip'`, no [primeiro notebook](../codigo/01_limpeza_csv_zeeschuimer.ipynb), que deixamos aqui como registro). Só no reprocessamento **116 comentários** voltaram.

E justamente as aspas costumam marcar a ironia e o deboche: *"essa" mulher*, *"menina"*.

**Para levar:** confira sempre quantas linhas entraram e quantas saíram. Se puder, leia direto o NDJSON, como faz o [segundo script](../codigo/02_limpeza_pseudonimizacao_ndjson.py). A ferramenta também decide o que chega ao arquivo.

## Versionar o corpus
O corpus mudou três vezes até ficar estável:

| Versão | Comentários | Postagens | Perfis |
|---|---|---|---|
| Primeira limpeza | 4.007 linhas | 117 | 2.907 |
| Só respostas de terceiros | 3.844 | 104 | 2.809 |
| Reprocessada (a que vale) | **3.958** | **111** | **2.869** |

**Para levar:** guarde cada versão com a data no nome e anote o que mudou de uma para outra. Quando um número não bater, é esse registro que salva.

## O modelo vê a escala, mas perde a ironia
O classificador reconheceu bem a violência em geral, mas reconheceu pouco mais de um terço da trollagem que a leitura humana tinha identificado.

**Para levar:** a diferença mostra onde a violência se esconde, nas coisas que dependem do contexto. Os comentários que o modelo não reconheceu foram os que mais pediram leitura de perto.

## O apelido que só ofende quem conhece
O termo mais repetido contra a deputada não era um xingamento comum, mas um apelido tirado de um personagem humorístico da TV. Nenhuma lista genérica de palavras ofensivas o encontraria.

**Para levar:** leia uma amostra antes de montar as listas de busca. Os ataques mais frequentes podem ser locais, históricos ou disfarçados de piada.

## Muita gente, uma vez só
Esperávamos poucos perfis organizados. O que apareceu foi o contrário: a maior parte dos ataques veio de pessoas que comentaram uma única vez.

**Para levar:** conte também os perfis, e não só os comentários. A dispersão diz algo sobre como a violência se espalha.

## Quem apoia curta, quem ataca responde
As postagens tiveram muitas curtidas, mas poucas respostas de apoio. Dos 1.096 comentários lidos à mão, só 94 eram de apoio.

**Para levar:** o espaço das respostas não representa o público inteiro. Olhe as curtidas também antes de concluir sobre a recepção.
