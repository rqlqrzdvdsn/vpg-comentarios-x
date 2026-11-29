# 1. Coletar

## O recorte que usamos
- **O quê:** comentários publicados em resposta às postagens de uma deputada federal no X.
- **Quando:** de 1º de janeiro a 11 de fevereiro de 2026, cerca de seis semanas.
- **Resultado:** 111 postagens e 3.958 comentários de 2.869 perfis diferentes.

Seis semanas parecem pouco, mas bastaram: o período juntou postagens do dia a dia do mandato e temas muito polarizados, o que já dá volume e variedade.

> 💡 **Para adaptar:** escolha um período que tenha os dois tipos de postagem, as rotineiras e as que "explodem". É na comparação entre elas que aparece o padrão.

## A ferramenta
Usamos o [Zeeschuimer](https://github.com/digitalmethodsinitiative/zeeschuimer), uma extensão de navegador gratuita da Universidade de Amsterdã. Ela registra o que aparece na tela enquanto você navega e salva tudo com os metadados: autoria, data, link e a postagem a que o comentário responde.

Como funciona, na prática:
1. Instale a extensão e ative a captura para o X.
2. Abra cada postagem do perfil e role os comentários até o fim, abrindo as respostas escondidas.
3. Exporte em **NDJSON**, o formato que a extensão gera, com um registro por linha.

A coleta é manual e não usa a API paga da plataforma, o que torna o método acessível a quem não tem verba.

## O que fica de fora
Vale saber antes de começar:
- **Comentários apagados** antes da sua captura não aparecem. Quanto antes você coletar, menos se perde.
- **A plataforma decide o que mostra.** Algumas respostas ficam escondidas ou demoram a carregar, e o algoritmo media o que chega à tela.
- **Respostas sem origem:** alguns comentários chegam sem a postagem a que respondem. No nosso caso foram 50.

## Organizar desde o início
Cada comentário foi tratado como um documento, com seu contexto: quem escreveu, quando, onde, em que formato, em resposta a quê e com quanto engajamento. É o modelo **5W2H** (Ferreira; Ferreira, 2025), que ajuda a não transformar o comentário em uma linha solta de planilha.

As colunas que usamos estão no [dicionário de dados](dicionario-de-dados.md).

➡️ Próximo passo: [Limpar e proteger](2-limpar-e-proteger.md)
