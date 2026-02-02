from io_json import load_from_json, save_to_json
from io_txt import load_from_txt, save_to_txt
from mongo_utils import json_to_mongo, mongo_to_json

dane = []

def menu():
    print("\n=== MENU GŁÓWNE ===")
    print("1. Wczytaj dane z pliku JSON")
    print("2. Zapisz dane do pliku JSON")
    print("3. Wczytaj dane z pliku TXT")
    print("4. Zapisz dane do pliku TXT")
    print("5. Wczytaj dane z pliku JSON i zapisz do MongoDB")
    print("6. Wczytaj dane z MongoDB i zapisz do JSON")
    print("0. Zakończ")

while True:
    menu()
    choice = input("Wybierz opcję: ")

    if choice == "1":
        filename = input("Podaj nazwę pliku JSON: ")
        dane = load_from_json(filename)

    elif choice == "2":
        filename = input("Podaj nazwę pliku JSON do zapisu: ")
        save_to_json(filename, dane)

    elif choice == "3":
        filename = input("Podaj nazwę pliku TXT: ")
        dane = load_from_txt(filename)

    elif choice == "4":
        filename = input("Podaj nazwę pliku TXT do zapisu: ")
        save_to_txt(filename, dane)

    elif choice == "5":
        filename = input("Podaj nazwę pliku JSON: ")
        dane = load_from_json(filename)
        json_to_mongo(dane)

    elif choice == "6":
        dane = mongo_to_json()
        filename = input("Podaj nazwę pliku JSON do zapisu: ")
        save_to_json(filename, dane)

    elif choice == "0":
        print("Koniec programu")
        break

    else:
        print("Niepoprawna opcja")
