# Dicionário de dados

As colunas da planilha de trabalho e o que cada uma registra. Serve de modelo para organizar a sua. Descreve as colunas da planilha final do corpus (que **não é publicada**; ver [dados/README.md](../dados/README.md)) e o elemento do modelo 5W2H a que cada uma corresponde (Ferreira; Ferreira, 2025).

| Coluna | O que registra | 5W2H |
|---|---|---|
| `post_data` | Data e hora da postagem da deputada | Quando |
| `post_link` | Endereço da postagem no X | Onde |
| `post_texto` | Texto da postagem que recebeu o comentário | O quê |
| `post_likes` / `post_replies` | Curtidas e respostas da postagem | Quanto |
| `comentario_id` | Identificador do comentário na plataforma | Onde |
| `comentario_data` | Data e hora do comentário | Quando |
| `comentario_texto_original` | Texto do comentário como exportado, sem alteração | O quê |
| `comentario_texto_limpo` | Texto sem a menção obrigatória, URLs e artefatos de codificação | O quê |
| `texto_modelo` | Texto enviado ao classificador (inclui a descrição do BLIP quando há imagem) | Como |
| `tem_midia_apenas` / `url_midia` / `BLIP` | Indica comentário só com imagem, o endereço da mídia e a descrição gerada pelo BLIP | Como |
| `autor_codigo` | Código pseudonimizado do autor (`usuario_0001` e seguintes) | Quem |
| `autor_seguidores` | Número de seguidores do autor no momento da coleta | Quem |
| `comentario_likes` / `comentario_replies` / `comentario_impressoes` | Curtidas, respostas e visualizações do comentário | Quanto |
| `categoria_discurso` / `subcategoria` | Classificação manual, segundo o livro de códigos | Por quê |
| `trecho_evidencia` / `observacoes` | Trecho que justifica a classificação e anotações | Por quê |
| `categoria_modelo` / `subcategoria_predita` | Classificação automática nas etapas 1 e 2 | Por quê |
| `confianca_s1` / `confianca_s2` / `revisar_s1` / `revisar_s2` | Confiança do modelo em cada etapa e marcação para revisão humana | Como |
| `origem_classificacao` / `origem` | Se a classificação veio da anotação manual ou do modelo | Como |
| `categorias_lista` / `subcategorias_lista` | Categorias em formato de lista, para comentários com mais de uma | Por quê |

⚠️ `comentario_id`, `post_link` e `url_midia` permitem chegar à fonte no X. Por isso a planilha não é publicada.
