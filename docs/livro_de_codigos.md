# Livro de códigos: sistema de categorias

Corresponde aos Quadros 1 e 2 do TCC. Este repositório traz só as definições e as contagens; os exemplos do corpus ficam no TCC.

O sistema foi elaborado principalmente a partir da cartilha do Observatório de Violência Política contra a Mulher (2021) e da cartilha do LEGH/UFSC (2025).

**Anotação múltipla:** quando um comentário cabia em mais de uma categoria, foram atribuídas todas as pertinentes, e não só a predominante. No banco de dados, as classificações múltiplas aparecem nas colunas `categorias_lista` e `subcategorias_lista`.

**Contagens:** número de comentários no conjunto anotado manualmente (1.096 comentários).

| Categoria | Subcategoria | Nº | Definição |
|---|---|---|---|
| Violência Simbólica e de Gênero | Estereótipos e Papéis Sociais | 26 | Comentários que limitam a mulher ao espaço doméstico ou à função de mãe. |
| | Ataque à Aparência e Deslegitimação Intelectual | 146 | Questionar a capacidade profissional ou intelectual apenas por ser mulher. |
| Violência Moral e Psicológica | Ataque Reputacional | 313 | Uso de xingamentos, ódio partidário, calúnias e difamação para minar a imagem pública. |
| | Ameaças e Intimidação | 87 | Mensagens que visam gerar medo ou forçar a desistência do cargo. |
| Violência Digital Específica | Trollagem e Ataques Coordenados | 102 | Ações performáticas para desestabilizar conversas ou enxurradas de críticas em massa. |
| | Desinformação (Fake News) | 76 | Divulgação de fatos inverídicos ou imagens manipuladas (montagens). |
| Violência Interseccional | Ódio Baseado em Raça | 103 | Ataques que focam na cor da pele, no cabelo, nos traços físicos ou na etnia da vítima. |
| | Ódio Baseado em Identidade | 12 | Ataques que focam na identidade de gênero ou na orientação sexual da vítima. |
| | Ódio Baseado em Identidade Religiosa | 0 | Ataques à religião da vítima. |
| Interação Neutra | Pergunta Direta | 56 | Pedir informações ou explicações sobre o tema. |
| | Debate de Ideias | 330 | Discordar ou apresentar outras ideias que dialogam com a postagem, sem xingamentos ou ofensas à mulher. |
| Engajamento Positivo e Sororidade | Solidariedade | 80 | Mensagens de suporte, incentivo e concordância de ideias. |
| | Elogio e Mérito | 14 | Reconhecimento da inteligência, beleza ou competência. |
| | Defesa Ativa | 0 | Respostas que cortam ataques de outras pessoas. |
| Comunicação Visual (Emojis e Imagens) | Positivos (Apoio) | 7 | Emojis que transmitem carinho, força ou concordância. |
| | Negativos (Ataque) | 134 | Símbolos usados para ridicularizar, expressar nojo ou raiva. |
| | Ambíguos (Dúvida/Deboche) | 16 | Símbolos que dependem do contexto para saber se são bons ou ruins. |

## Da categoria ao eixo de análise

As categorias descrevem a **forma** da violência e servem para treinar o modelo e medir o conjunto. Os cinco eixos da seção 3.3 descrevem o **alvo** do ataque: corpo e aparência; racialização; deslegitimação intelectual e política; maternidade e feminilidade; silenciamento e ameaça.

| Eixo | Dialoga com |
|---|---|
| Corpo e aparência | Ataque à Aparência e Deslegitimação Intelectual |
| Racialização | Ódio Baseado em Raça |
| Deslegitimação intelectual e política | Ataque Reputacional e a subcategoria de aparência e intelecto |
| Maternidade e feminilidade | Estereótipos e Papéis Sociais |
| Silenciamento e ameaça | Ameaças e Intimidação |

A Violência Digital Específica não vira eixo porque descreve um modo de circulação, e não um alvo: ela atravessa todos os eixos. Os termos usados para contar cada eixo estão em [termos_eixos.md](termos_eixos.md).
