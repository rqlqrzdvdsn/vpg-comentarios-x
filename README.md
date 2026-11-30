# Violência política de gênero e raça nos comentários do X: um guia aberto

Quando uma parlamentar negra publica nas redes, o que chega de volta nos comentários? Este repositório reúne **o caminho** que usamos para responder a essa pergunta no caso da deputada federal Talíria Petrone: como coletar os comentários, limpar o material, proteger quem comenta, ler e classificar, e contar sem perder a interpretação.

Ele foi pensado para ser **usado, adaptado e melhorado** por outras pessoas:
- quem quer estudar outra parlamentar, outra eleição ou outra rede;
- quem quer só um livro de códigos para começar;
- quem procura inspiração para fazer pesquisa com redes sociais com cuidado ético.

> 🔒 **Aqui não há comentários coletados.** Há o método, os materiais e o código. Os dados identificam pessoas e não são publicados ([por quê](guia/cuidados.md)).

## O caminho

| | Passo | Para quê |
|---|---|---|
| 1 | [Coletar](guia/1-coletar.md) | Juntar os comentários de um perfil e saber o que fica de fora |
| 2 | [Limpar e proteger](guia/2-limpar-e-proteger.md) | Tirar ruído sem mexer nas palavras e pseudonimizar quem comenta |
| 3 | [Ler e classificar](guia/3-ler-e-classificar.md) | Um livro de códigos pronto para adaptar, a anotação à mão e, se quiser, um modelo de linguagem |
| 4 | [Contar e interpretar](guia/4-contar-e-interpretar.md) | Contar por palavras sem confundir número com análise |
| 🛡️ | [Cuidados](guia/cuidados.md) | Ética, LGPD e o que nunca publicar |
| 🧭 | [Aprendizados do caminho](guia/aprendizados-do-caminho.md) | O que a gente descobriu fazendo e que pode poupar tempo de quem vem depois |

## O que tem nas pastas

- `guia/`: os passos acima, em texto.
- `codigo/`: notebooks e scripts em Python.
  - `01_limpeza_csv_zeeschuimer.ipynb`: limpeza do CSV exportado.
  - `02_limpeza_pseudonimizacao_ndjson.py`: leitura direta da exportação, com pseudonimização por chave secreta.
  - `03_contagem_eixos.py`: contagem dos eixos de análise.
- `decisoes/`: o registro das escolhas de método e do porquê de cada uma.
- `dados/`: só um exemplo **inventado**, para testar o script de contagem.

Para testar a contagem:
```
pip install pandas
python codigo/03_contagem_eixos.py dados/exemplo_ficticio.csv
```

## Quer contribuir?

- **Uma ideia, uma dúvida ou algo que pode melhorar:** abra uma [issue](../../issues).
- **Uma mudança no código ou nos textos:** mande um pull request.
- **Ao reutilizar:** cite a fonte e mantenha o mesmo cuidado com os dados das pessoas que comentam.

## Sobre esta pesquisa

O material nasceu como pesquisa de iniciação científica, com bolsa PIBIC/CNPq, dentro do projeto **"Impasses para a presença de mulheres em espaços de poder: assédio nas universidades e violência política de gênero (estudo comparado entre América Latina e França)"**:
- desenvolvido no Laboratório de Estudos de Gênero e História (LEGH/UFSC);
- financiado pelo Conselho Nacional de Desenvolvimento Científico e Tecnológico (CNPq), processo nº 406634/2023-8.

Depois, a pesquisa se desdobrou no Trabalho de Conclusão de Curso *Entre a presença digital e a violência: discurso de ódio e impasses para mulheres negras na política a partir do caso de Talíria Petrone*:
- Curso de Graduação em História, Universidade Federal de Santa Catarina, 2026.
- Orientação de Janine Gomes da Silva.

O fluxo metodológico também é discutido no artigo de Davidson, Decker e Silva (no prelo).

**Como citar**
DAVIDSON, Raquel de Queiroz. **Violência política de gênero e raça nos comentários do X**: um guia aberto. [S. l.]: GitHub, 2026. Disponível em: https://github.com/rqlqrzdvdsn/vpg-comentarios-x. Acesso em: [data de acesso].

**Apoio**
Esta pesquisa contou com o apoio do CNPq (processo nº 406634/2023-8) e do programa PIBIC/CNPq-UFSC.

**Licenças**
- Textos: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.pt_BR).
- Código: MIT ([LICENSE](LICENSE)).
