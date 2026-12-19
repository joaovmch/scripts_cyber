# Pré-visualização segura de uma mensagem MIME com dados informados voluntariamente.
# Não captura teclas, não autentica em SMTP e não transmite e-mails.

from email.mime.text import MIMEText

EMAIL_ORIGEM = "usuario1@example.com"
EMAIL_DESTINO = "usuario2@example.com"
SENHA_EMAIL = "XXXXXXXXXXXXXXXXXXXXXXXX"  # 24 caracteres fictícios; não é utilizada.

def criar_previa_email():
    texto = input("Digite um texto fictício para a prévia: ")
    msg = MIMEText(texto, _charset="utf-8")
    msg["Subject"] = "Prévia educacional de mensagem"
    msg["From"] = EMAIL_ORIGEM
    msg["To"] = EMAIL_DESTINO
    print("\n--- PRÉVIA MIME (NÃO ENVIADA) ---")
    print(msg.as_string())
    print("Nenhuma conexão SMTP foi realizada.")

def main():
    criar_previa_email()

if __name__ == "__main__":
    main()
