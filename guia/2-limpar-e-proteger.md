# 2. Limpar e proteger

## Limpar sem mexer nas palavras
Dado da internet chega bagunçado: capturas repetidas, caracteres estranhos da exportação, menções e links. A regra que seguimos foi tirar o ruído **sem alterar nenhuma palavra** dos comentários.

O que sai do texto que vai para a análise:
- a menção ao perfil (`@...`) que o X coloca no começo de toda resposta;
- os links;
- os artefatos de codificação da exportação, por exemplo `\‚` no lugar de vírgula.

O que fica:
- **o texto original, numa coluna própria.** Dá para conferir qualquer comentário depois;
- **a grafia de quem escreveu, com os erros.** Corrigir seria apagar parte do documento.

Com duplicatas há uma distinção importante (ver [decisão 0002](../decisoes/0002-textos-repetidos-mantidos.md)):
- **A mesma captura repetida** sai.
- **Comentários diferentes com o mesmo texto** ficam, com uma marca. Copiar e colar a mesma mensagem pode ser sinal de ataque coordenado, e apagar esses casos esconderia o fenômeno.

**Comentários só com imagem:** no nosso corpus foram 433. Eles foram descritos em texto por um modelo de descrição de imagens (BLIP), para também entrarem na leitura.

## Proteger quem comenta
Os comentários são públicos, mas isso não quer dizer que possam circular com o nome de quem escreveu. Opinião política e origem racial são **dados sensíveis** pela Lei Geral de Proteção de Dados (LGPD).

O que fizemos:
- **Nomes de usuário viram códigos** (`usuario_0001`, `usuario_0002`…).
- **No script mais novo, o código sai de uma chave secreta** (HMAC). A chave fica guardada fora dos dados. Sem ela, ninguém reverte o código, e o mesmo perfil recebe o mesmo código em coletas diferentes (ver [decisão 0001](../decisoes/0001-pseudonimizacao-com-chave-separada.md)).
- **Imagens podem mostrar rostos.** Por isso ficam numa pasta restrita.

> ⚠️ Trocar o nome por um código não basta se o identificador do comentário ou o link continuarem na planilha: eles levam direto ao perfil. Por isso a planilha de trabalho não é publicada. Mais em [Cuidados](cuidados.md).

## O código
- [`codigo/01_limpeza_csv_zeeschuimer.ipynb`](../codigo/01_limpeza_csv_zeeschuimer.ipynb): limpeza a partir do CSV exportado, para rodar no Google Colab.
- [`codigo/02_limpeza_pseudonimizacao_ndjson.py`](../codigo/02_limpeza_pseudonimizacao_ndjson.py): versão mais robusta. Lê direto o NDJSON, remove duplicatas e pseudonimiza com chave secreta. Cada bloco `# %%` é uma célula do Colab.

> 💡 Prefira o segundo. Ler o NDJSON direto evita um problema do CSV que conto em [Aprendizados do caminho](aprendizados-do-caminho.md).

➡️ Próximo passo: [Ler e classificar](3-ler-e-classificar.md)
