# Violência política de gênero e raça nos comentários do X: material de pesquisa

Material complementar do Trabalho de Conclusão de Curso *Entre a presença digital e a violência: discurso de ódio e impasses para mulheres negras na política a partir de Talíria Petrone*:
- Curso de Graduação em História, Universidade Federal de Santa Catarina (UFSC), 2026.
- Orientação: Profa. Dra. Janine Gomes da Silva.
- A pesquisa integra o projeto PIBIC/CNPq do Laboratório de Estudos de Gênero e História (LEGH/UFSC).

O repositório reúne **o método, e não os dados**: o protocolo de coleta, o livro de códigos, o dicionário de dados, as métricas do classificador e o código de tratamento. Os comentários coletados não são publicados (ver [dados/README.md](dados/README.md)).

## O que tem aqui

| Pasta ou arquivo | Conteúdo | No TCC |
|---|---|---|
| [docs/protocolo_coleta.md](docs/protocolo_coleta.md) | Coleta, tratamento, versões do corpus, limitações | Apêndice A |
| [docs/livro_de_codigos.md](docs/livro_de_codigos.md) | Categorias, definições, contagens e relação com os eixos | Quadros 1 e 2 (Apêndice B) |
| [docs/metricas_classificador.md](docs/metricas_classificador.md) | BERTimbau, etapas, precisão, recall e F1 | Apêndice C |
| [docs/dicionario_de_dados.md](docs/dicionario_de_dados.md) | Colunas da planilha do corpus e o modelo 5W2H | Só aqui (citado na seção 3.1) |
| [docs/termos_eixos.md](docs/termos_eixos.md) | Expressões usadas na contagem dos eixos | Apêndice D |
| [docs/decisoes/](docs/decisoes/) | Decisões de método: pseudonimização, textos repetidos, dados não publicados | — |
| [codigo/01_limpeza_csv_zeeschuimer.ipynb](codigo/01_limpeza_csv_zeeschuimer.ipynb) | Limpeza do CSV exportado (versão de março de 2026, com o erro das aspas, mantido como registro) | Seção 3.1 e Apêndice A |
| [codigo/02_limpeza_pseudonimizacao_ndjson.py](codigo/02_limpeza_pseudonimizacao_ndjson.py) | Leitura direta do NDJSON, deduplicação e pseudonimização com chave (HMAC), pensada para as próximas coletas | Agenda futura (Considerações finais) |
| [codigo/03_contagem_eixos.py](codigo/03_contagem_eixos.py) | Contagem dos eixos da seção 3.3 | Apêndice D |
| [dados/](dados/) | Só um exemplo **fictício** para testar o script | — |

## Como rodar a contagem dos eixos
```
pip install pandas
python codigo/03_contagem_eixos.py dados/exemplo_ficticio.csv
```

## Ética e proteção de dados
- Só foram coletados conteúdos de acesso público.
- Os autores foram pseudonimizados.
- A correspondência entre códigos e perfis não é publicada, nem os comentários, os identificadores ou as imagens.

A pesquisa segue a Lei Geral de Proteção de Dados (Lei nº 13.709/2018) e a Resolução nº 510/2016 do Conselho Nacional de Saúde, art. 1º, parágrafo único, incisos II e III.

## Use, adapte, melhore
Este material foi pensado para ser **coletivo**. Ele pode ser usado:
- como ponto de partida para estudar a violência política contra outras parlamentares;
- para adaptar o livro de códigos a outras plataformas;
- para melhorar os scripts;
- ou só como inspiração para pensar método e ética na pesquisa com redes sociais.

Para contribuir:
- **Sugestões, dúvidas e erros encontrados:** abra uma [issue](../../issues).
- **Melhorias no código ou nos documentos:** envie um pull request.
- **Ao reutilizar:** cite a fonte (abaixo) e mantenha o cuidado com os dados das pessoas que comentam. Nada de publicar comentários, nomes de usuário ou identificadores.

## Como citar
DAVIDSON, Raquel de Queiroz. **Violência política de gênero e raça nos comentários do X**: material de pesquisa. [S. l.]: GitHub, 2026. Disponível em: https://github.com/rqlqrzdvdsn/vpg-comentarios-x. Acesso em: [data de acesso].

## Licenças
- Textos da pasta `docs/`: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pt_BR).
- Código da pasta `codigo/`: licença MIT (arquivo [LICENSE](LICENSE)).
