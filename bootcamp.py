import json
import sys
from pathlib import Path

DATA_FILE = Path("data.json")


def load_data():
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)


def add_expense(amount, description):
    if amount <= 0:
        raise ValueError("Valor deve ser positivo")

    data = load_data()
    data.append({"amount": amount, "description": description})
    save_data(data)


def list_expenses():
    return load_data()


def total_expenses():
    return sum(item["amount"] for item in load_data())


def main():
    if len(sys.argv) < 2:
        print("Uso: add | list | total")
        return

    command = sys.argv[1]

    if command == "add":
        try:
            amount = float(sys.argv[2])
            description = sys.argv[3]
        except (IndexError, ValueError):
            print("Uso correto: add <valor> <descricao>")
            return

        add_expense(amount, description)
        print("Gasto adicionado!")

    elif command == "list":
        for item in list_expenses():
            print(f'{item["description"]}: R${item["amount"]}')

    elif command == "total":
        print(f"Total: R${total_expenses()}")

    else:
        print("Comando inválido")


if __name__ == "__main__":
    main()