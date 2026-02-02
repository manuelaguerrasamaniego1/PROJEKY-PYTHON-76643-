import json

def load_from_json(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)

        if not isinstance(data, list):
            raise ValueError("Dane w pliku JSON nie są listą")

        print(f"Wczytano {len(data)} rekordów z pliku JSON")
        return data

    except FileNotFoundError:
        print("Nie znaleziono pliku JSON")
    except json.JSONDecodeError:
        print("Błędny format JSON")
    except Exception as e:
        print("Błąd:", e)

    return []


def save_to_json(filename, data):
    if not data:
        print("Brak danych do zapisania")
        return

    try:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

        print("Dane zapisane do pliku JSON")

    except Exception as e:
        print("Błąd zapisu:", e)
