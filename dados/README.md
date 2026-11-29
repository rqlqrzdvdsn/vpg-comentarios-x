# Por que não há dados aqui

Os comentários coletados **não são publicados**, nem parcialmente:

- O identificador de cada comentário (`comentario_id`) e o próprio texto, buscado no X, levam direto ao perfil de quem escreveu. Isso anula a pseudonimização.
- Opiniões políticas e dados sobre origem racial são dados sensíveis pela Lei Geral de Proteção de Dados (Lei nº 13.709/2018, art. 5º, II, e art. 11).
- A pesquisa segue a Resolução nº 510/2016 do Conselho Nacional de Saúde.

A decisão está registrada em [docs/decisoes/0003-dados-de-trabalho-nao-publicados.md](../docs/decisoes/0003-dados-de-trabalho-nao-publicados.md).

O único arquivo desta pasta, `exemplo_ficticio.csv`, tem **frases inventadas** e códigos de autor que não existem no corpus. Ele serve só para testar o script de contagem:

```
python codigo/03_contagem_eixos.py dados/exemplo_ficticio.csv
```

Pedidos de acesso aos dados, para fins de pesquisa, devem ser feitos ao Laboratório de Estudos de Gênero e História (LEGH/UFSC).
