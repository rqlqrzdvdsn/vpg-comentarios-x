# -*- coding: utf-8 -*-
"""
Contagem dos eixos da análise (ver guia/4-contar-e-interpretar.md).

Uso:
    python 03_contagem_eixos.py caminho/para/corpus.csv

O CSV precisa ter as colunas `comentario_texto_limpo` e `autor_codigo`
(ver guia/dicionario-de-dados.md). O script só imprime números: nenhum
texto de comentário e nenhum código de autor aparece na saída.

Os números indicam a ordem de grandeza de cada padrão. A busca por palavras
também encontra usos que não são ataques e deixa de fora grafias imprevistas;
por isso, todo comentário usado como exemplo deve ser lido um a um.
"""
import sys

import pandas as pd

# Expressões regulares de guia/4-contar-e-interpretar.md, sem distinção entre maiúsculas e minúsculas.
# O eixo "maternidade e feminilidade" não tem contagem por palavras: os termos
# (louça, tanque, cozinha, filho) aparecem sobretudo em comentários que não são
# ataques, e os exemplos foram localizados pela leitura.
EIXOS = {
    "Corpo e aparência": r"feia|feio|cara de|nojent|cabelo|bombril",
    "  só 'bombril'": r"bombril",
    "Racialização": r"coalhada|qualhada|cocada",
    "  'sinhá' como palavra inteira": r"\bsinh[áa]\b",
    "Deslegitimação intelectual e política": r"burr|jumenta|analfabet|ignorant|retardad",
    "Silenciamento e ameaça": r"\bcala\b|\bcale\b",
    "  menções a Marielle Franco": r"mariel",
}


def contar(df: pd.DataFrame) -> pd.DataFrame:
    texto = df["comentario_texto_limpo"].fillna("").astype(str)
    linhas = []
    for eixo, padrao in EIXOS.items():
        achou = texto.str.contains(padrao, case=False, regex=True)
        linhas.append({
            "eixo": eixo,
            "comentarios": int(achou.sum()),          # cada comentário conta uma vez por eixo
            "autores": int(df.loc[achou, "autor_codigo"].nunique()),
        })
    return pd.DataFrame(linhas)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python 03_contagem_eixos.py caminho/para/corpus.csv")
    corpus = pd.read_csv(sys.argv[1], dtype=str, encoding="utf-8-sig")
    print(f"Comentários no arquivo: {len(corpus)}\n")
    print(contar(corpus).to_string(index=False))
