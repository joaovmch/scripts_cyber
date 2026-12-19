# Relato de experiência

Durante o desafio da DIO, acompanhei as aulas e reproduzi os exemplos apresentados pela professora, copiando os códigos e acompanhando a explicação de cada etapa.

## Ransomware

O exercício utilizou dois arquivos de texto fictícios: `dados_confidenciais.txt` e `senhas.txt`. As capturas fornecidas mostram a criptografia e a restauração desses documentos no ambiente Linux utilizado.

A dificuldade inicial estava na reversão da criptografia. Na revisão foram identificados problemas relacionados à preservação da chave e à chamada da função principal do script de descriptografia. Também foram ajustados os caminhos dos arquivos.

Para a publicação pública, a demonstração foi adaptada para criar cópias criptografadas e restauradas em diretórios separados, sem sobrescrever os documentos originais.

## Keylogger e ambiente Linux

Acompanhei o exemplo baseado em `pynput` e compreendi a ideia geral de um listener para eventos do teclado. Entretanto, no Linux utilizado, não consegui confirmar a captura global de teclas nem a comunicação esperada entre o listener e o teclado. As imagens documentam o código estudado, mas não comprovam captura global funcional.

O segundo exemplo tentava integrar o registro com SMTP. Na análise foram identificados erros de escrita, capitalização, nomes de funções e escopo. O envio de e-mail não foi validado.

Para a versão pública, o código executável foi substituído por demonstrações explícitas: entrada voluntária de texto no terminal e prévia de mensagem MIME sem transmissão.

## Aprendizados

- A importância de preservar a chave correta para recuperar dados.
- Como caminhos de arquivos dependem da localização do script e da pasta de execução.
- Como uma função definida, mas não chamada, impede a execução esperada.
- Que bibliotecas que interagem com teclado podem depender do ambiente gráfico e das permissões disponíveis.
- Que capturar e transmitir teclas pode expor informações privadas e exige cuidado ético e técnico.

## Limitações

As capturas são evidências visuais do teste original relatado. Não há alegação de teste automatizado ou validação por hash no computador do aluno. A captura global de teclado e o envio de e-mail não tiveram funcionamento integral comprovado.
