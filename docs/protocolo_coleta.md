# Protocolo de coleta e tratamento

Corresponde ao Apêndice A do TCC.

| Etapa | O que foi feito |
|---|---|
| **Recorte** | Comentários publicados em resposta às postagens do perfil da deputada federal Talíria Petrone no X entre 1º de janeiro e 11 de fevereiro de 2026. |
| **Coleta** | Extensão de navegador [Zeeschuimer](https://github.com/digitalmethodsinitiative/zeeschuimer), da Universidade de Amsterdã, que registra os dados exibidos durante a navegação manual. Exportação em NDJSON em 11 e 12 de fevereiro de 2026 e conversão para CSV. |
| **Tratamento** | Scripts em Python no Google Colab (pasta `codigo/`). Do texto limpo foram removidos a menção obrigatória ao perfil no início das respostas, as URLs e os artefatos de codificação da exportação. Nenhuma palavra dos comentários foi alterada, e o texto original foi preservado em coluna própria. |
| **Imagens** | Os 433 comentários compostos apenas por imagens foram descritos em texto pelo modelo BLIP, para que também entrassem na classificação. |
| **Pseudonimização** | Nomes de usuário substituídos por códigos sequenciais (`usuario_0001` e seguintes), conforme o art. 7º, IV, da Lei nº 13.709/2018. A correspondência entre códigos e perfis não é publicada. Ver [decisoes/0001](decisoes/0001-pseudonimizacao-com-chave-separada.md). |
| **Citação** | Comentários reproduzidos no TCC sem identificação de usuário. |

## Versões do corpus

| Data | Versão | Comentários | Postagens | Autores |
|---|---|---|---|---|
| 24/03/2026 | Limpa | 4.007 linhas | 117 | 2.907 |
| 25/03/2026 | Filtrada (só respostas de terceiros) | 3.844 | 104 | 2.809 |
| a partir de 08/04/2026 | **Reprocessada: base da análise** | **3.958** | **111** | **2.869** |

A versão reprocessada manteve 3.842 dos 3.844 comentários anteriores, retirou 2 e acrescentou 116. Os 116 acrescentados tinham sido descartados porque a leitura do CSV pulava as linhas que continham aspas: em `codigo/01_limpeza_csv_zeeschuimer.ipynb`, `pd.read_csv(..., on_bad_lines='skip')`. O notebook foi mantido aqui como registro desse erro, que o TCC discute na seção 3.1.

Outros 50 comentários do corpus final são respostas cuja postagem de origem não pôde ser identificada na exportação.

## Limitações
- Ficam de fora os comentários apagados ou removidos antes da captura.
- A coleta depende do que a plataforma exibe durante a navegação.
- A visibilidade das respostas passa por mediação algorítmica.
