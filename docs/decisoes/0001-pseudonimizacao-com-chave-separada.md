# Pseudonimização com chave guardada separada dos dados

Os perfis viram `usuario_NNNN` por meio de um hash com chave secreta (HMAC-SHA256). A chave fica nos Secrets do Colab e a tabela de códigos guarda só hash → código, sem @ nem id. Assim o mesmo perfil recebe o mesmo código no corpus de jan–fev e no de março, e nenhum arquivo isolado permite reidentificar alguém. É a "informação adicional mantida separadamente" que a LGPD exige para a pseudonimização (art. 13, § 4º).

## Opções consideradas

- **Tabela @ → código**: mais simples, mas vira um arquivo de reidentificação que pode vazar junto com os dados.
- **Hash sem chave**: qualquer pessoa reverte calculando o hash de @ conhecidos.
- **Anonimização sem retorno**: impede que os pseudônimos fiquem consistentes entre os corpora e impede conferir a fonte.

## Consequências

Se a chave for perdida, os novos corpora não terão mais os mesmos códigos dos anteriores. Por isso ela precisa de cópia segura fora do Colab, e o mesmo valor deve ser usado em todos os corpora.
