# Termos usados na contagem dos eixos

Corresponde ao Apêndice E do TCC. O script está em [codigo/03_contagem_eixos.py](../codigo/03_contagem_eixos.py).

**Como foi contado**
- Busca por expressões regulares no texto limpo dos 3.958 comentários (coluna `comentario_texto_limpo`), sem distinção entre maiúsculas e minúsculas, em Python (pandas).
- Cada comentário conta uma vez por eixo, mesmo que traga mais de um termo.
- A busca também encontra usos que não são ataques e deixa de fora grafias imprevistas. Os números indicam a ordem de grandeza de cada padrão, e os comentários citados no TCC foram lidos um a um.

| Eixo | Expressão | Comentários | Autores |
|---|---|---|---|
| Corpo e aparência | `feia\|feio\|cara de\|nojent\|cabelo\|bombril` | 47 | 44 |
| ↳ só "bombril" | `bombril` | 4 | 1 |
| Racialização | `coalhada\|qualhada\|cocada` | 112 | 87 |
| ↳ "sinhá" como palavra inteira | `\bsinh[áa]\b` | 1 | — |
| Deslegitimação intelectual e política | `burr\|jumenta\|analfabet\|ignorant\|retardad` | 71 | 69 |
| Maternidade e feminilidade | sem contagem por palavras¹ | — | — |
| Silenciamento e ameaça | `\bcala\b\|\bcale\b` | 29 | 27 |
| ↳ menções a Marielle Franco | `mariel` | 10 | — |

¹ Os termos do eixo (louça, tanque, cozinha, filho) aparecem sobretudo em comentários sobre o gás de cozinha e o Bolsa Família, e não em ataques. Os exemplos citados no TCC foram localizados pela leitura.
