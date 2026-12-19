# Simulando um Malware de Captura de Dados em Python e Aprendendo a se Proteger

**Desafio educacional da DIO — Ransomware e Keylogger com Python**

Este projeto reúne o material acompanhado durante as aulas, dois arquivos fictícios de demonstração, análise dos erros encontrados, dificuldades no Linux e evidências visuais do estudo.

O objetivo é documentar o aprendizado sobre o funcionamento conceitual dessas ameaças e as medidas de prevenção. A versão pública foi preparada para demonstrações não destrutivas: os arquivos originais permanecem intactos e os exemplos de teclado não fazem captura global nem transmissão de dados.

## Estrutura

```text
scripts_cyber/
├── MALWARE/
│   ├── ransoware.py
│   ├── descriptografar.py
│   ├── chave.key
│   ├── LEIA-ISSO.txt
│   ├── dados_confidenciais.txt
│   └── senhas.txt
├── KEYLOGGER/
│   ├── keylogger.pyw
│   ├── keylogger_email.py
│   └── log.txt
├── DOCUMENTACAO/
├── IMAGENS/
└── README.md
```

Não há pasta `test_files/`. Os dois documentos fictícios ficam diretamente em `MALWARE/`, conforme a organização solicitada pelo autor.

## Dados fictícios usados no exercício

`MALWARE/dados_confidenciais.txt`:

```text
nome: Nome Sobrenome
insta: Instagram
senha: EXEMPLO_FICTICIO
```

`MALWARE/senhas.txt`:

```text
senha1: VALOR_FICTICIO_NAO_REAL
```

Os valores desta cópia pública são marcadores didáticos fictícios. Não são credenciais válidas e não devem ser reutilizados.

## Ransomware: experimento e versão pública

O estudo original acompanhou a criptografia de dois arquivos de texto e sua posterior restauração com Fernet. As capturas documentam a execução realizada durante o estudo no ambiente Linux utilizado.

Para a publicação, o script foi limitado aos dois nomes de arquivos de demonstração e adaptado para gerar cópias criptografadas em `MALWARE/saida_criptografada/`, sem sobrescrever os documentos originais. O script de descriptografia lê essas cópias e grava os resultados em `MALWARE/saida_restaurada/`.

A chave existente não é substituída, e os caminhos são resolvidos em relação ao próprio script. A versão pública é uma simulação didática não destrutiva; não percorre diretórios, não procura outros documentos e não bloqueia os arquivos originais.

## Keylogger: estudo e limitações

Durante as aulas, foi acompanhado um exemplo baseado em `pynput` para observar eventos do teclado e registrar conteúdo em arquivo. No ambiente Linux utilizado, o aluno não conseguiu confirmar a captura global de teclas nem a comunicação esperada entre o listener e o teclado. A integração SMTP também não foi validada.

Para evitar distribuir um programa que capture teclas de outros aplicativos, a versão pública de `keylogger.pyw` registra apenas texto digitado voluntariamente no terminal. `keylogger_email.py` monta uma prévia MIME de texto fornecido manualmente, sem autenticação SMTP nem envio.

Os campos demonstrativos seguem a captura: `usuario1@example.com`, `usuario2@example.com` e 24 caracteres `X`. Não são credenciais reais e não são utilizados para autenticação.

## Evidências visuais

O estudo foi documentado em 14 capturas de tela, organizadas e nomeadas na pasta local `IMAGENS/`. Elas registram os códigos acompanhados nas aulas, a execução de criptografia e restauração no teste original, os documentos restaurados e a análise do Keylogger.

**Estado da publicação:** os arquivos de imagem binários ainda não foram transferidos para este repositório. O pacote ZIP de entrega contém as 14 capturas originais; elas devem ser adicionadas à pasta `IMAGENS/` para que apareçam incorporadas nesta página.

O inventário e a descrição de cada captura estão em [`DOCUMENTACAO/evidencias.md`](DOCUMENTACAO/evidencias.md). As imagens do Keylogger documentam o código estudado, mas não comprovam captura global funcional nem envio de e-mail.

## Medidas de proteção

- Manter backups offline ou imutáveis e testar a restauração.
- Atualizar o sistema operacional e as aplicações.
- Utilizar privilégio mínimo e restringir permissões de escrita.
- Desconfiar de anexos e links inesperados.
- Revisar permissões de acessibilidade e captura concedidas a aplicativos.
- Utilizar autenticação multifator e gerenciador de senhas.

Mais detalhes em [`DOCUMENTACAO/medidas_de_protecao.md`](DOCUMENTACAO/medidas_de_protecao.md).

## Referências

- [Python — documentação oficial](https://docs.python.org/3/)
- [Cryptography — Fernet](https://cryptography.io/en/latest/fernet/)
- [pynput — limitações por plataforma](https://pynput.readthedocs.io/en/latest/limitations.html)
- [pynput — uso do teclado](https://pynput.readthedocs.io/en/latest/keyboard-usage.html)
- [GitHub Docs](https://docs.github.com/)

## Créditos

Projeto educacional desenvolvido a partir do desafio da DIO **“Simulando um Malware de Captura de Dados Simples em Python e Aprendendo a se Proteger”**. Os exemplos foram acompanhados durante as aulas e analisados criticamente, com correções e adaptações pontuais para esta versão pública.
