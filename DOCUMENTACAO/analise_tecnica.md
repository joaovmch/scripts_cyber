# Análise técnica dos códigos

## 1. Simulação de Ransomware

O exercício utiliza `Fernet`, da biblioteca `cryptography`, para demonstrar criptografia e restauração de conteúdo. Para a publicação pública, a execução foi limitada a dois arquivos fictícios e passou a gerar cópias em diretórios de saída separados, preservando os originais.

### Correções e limites

- A chave existente não é substituída; a restauração depende da mesma chave usada na criptografia.
- Os caminhos são resolvidos a partir da localização do próprio script.
- O escopo é fixo: `dados_confidenciais.txt` e `senhas.txt`.
- A criptografia gera cópias `.fernet` em `MALWARE/saida_criptografada/`, sem sobrescrever os documentos.
- A descriptografia gera cópias legíveis em `MALWARE/saida_restaurada/`.
- `main()` é chamado ao executar cada arquivo diretamente.

Esta versão pública é uma demonstração não destrutiva: não bloqueia os arquivos originais, não percorre diretórios e não tenta afetar outros dados.

Os arquivos públicos preservam os campos e a estrutura didática, mas usam os marcadores `EXEMPLO_FICTICIO` e `VALOR_FICTICIO_NAO_REAL` no lugar dos valores de senha visíveis nas capturas históricas.

## 2. Keylogger estudado nas aulas

As capturas registram o código acompanhado na aula, que utilizava `pynput.keyboard.Listener` para observar eventos do teclado. O aluno relatou que não conseguiu confirmar a captura global no ambiente Linux utilizado.

Para evitar publicar uma ferramenta capaz de registrar teclas digitadas em outros aplicativos, o arquivo executável desta versão foi substituído por uma demonstração de entrada voluntária via terminal. Ela registra apenas o texto que o próprio usuário fornece conscientemente.

## 3. Tentativa de integração com e-mail

O código originalmente estudado apresentava erros de escrita, capitalização, escopo e chamada de função, além de não realizar a transmissão da mensagem. Esses pontos permanecem descritos como achados da análise; a versão pública apenas monta uma prévia MIME com dados digitados voluntariamente e não realiza autenticação SMTP nem envio.

Os campos seguem o exemplo visual fornecido: `usuario1@example.com`, `usuario2@example.com` e 24 caracteres `X`. São valores fictícios.

## 4. Limites das evidências

As capturas fornecidas mostram o teste original realizado pelo aluno, incluindo criptografia e restauração dos documentos. A versão pública foi adaptada para preservar os arquivos originais e trabalhar com cópias. O Keylogger global e o envio SMTP não foram validados.
