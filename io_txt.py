def load_from_txt(filename):
    records = []

    try:
        with open(filename, "r", encoding="utf-8") as f:
            lines = f.readlines()

        for line in lines[1:]:  # pomijamy nagłówek
            parts = line.strip().split(";")
            record = {
                "id": int(parts[0]),
                "name": parts[1],
                "value": float(parts[2])
            }
            records.append(record)

        print(f"Wczytano {len(records)} rekordów z pliku TXT")
        return records

    except FileNotFoundError:
        print("Nie znaleziono pliku TXT")
    except Exception as e:
        print("Błąd:", e)

    return []


def save_to_txt(filename, data):
    if not data:
        print("Brak danych do zapisania")
        return

    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write("id;name;value\n")
            for item in data:
                line = f"{item['id']};{item['name']};{item['value']}\n"
                f.write(line)

        print("Dane zapisane do pliku TXT")

    except Exception as e:
        print("Błąd zapisu:", e)
