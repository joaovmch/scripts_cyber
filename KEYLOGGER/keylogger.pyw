# Demonstração segura de registro de texto informado voluntariamente.
# Não captura teclas globais, não monitora outros aplicativos e não roda ocultamente.

from pathlib import Path

ARQUIVO_LOG = Path(__file__).resolve().parent / "log.txt"

def main():
    print("Demonstração educacional: digite somente um texto fictício.")
    texto = input("Texto de teste: ")
    with ARQUIVO_LOG.open("a", encoding="utf-8") as arquivo:
        arquivo.write("[ENTRADA VOLUNTÁRIA] " + texto + "\n")
    print(f"Texto de demonstração registrado em: {ARQUIVO_LOG.name}")

if __name__ == "__main__":
    main()
