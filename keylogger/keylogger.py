# keylogger_demo.py
# Simulação educacional de registro de entradas
# Uso exclusivamente em ambiente controlado

from datetime import datetime

LOG_FILE = "logs.txt"


def save_log(text):
    with open(LOG_FILE, "a", encoding="utf-8") as file:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"[{timestamp}] {text}\n")


def main():
    print("=== Simulação Educacional de Registro de Entradas ===")
    print("Digite algo para registrar no arquivo logs.txt")
    print("Digite 'sair' para encerrar.\n")

    while True:
        user_input = input("Entrada: ")

        if user_input.lower() == "sair":
            print("Encerrando...")
            break

        save_log(user_input)
        print("Entrada registrada.\n")


if __name__ == "__main__":
    main()