# Projekt Python – Obsługa plików JSON, TXT oraz bazy MongoDB

## Opis projektu
Projekt jest aplikacją konsolową napisaną w języku Python, umożliwiającą
wczytywanie, przetwarzanie oraz zapisywanie danych w formatach JSON i TXT,
a także import i eksport danych do bazy danych MongoDB.

Aplikacja działa w trybie tekstowym i posiada proste menu umożliwiające
wybór odpowiednich operacji. Dane w programie reprezentują listę książek,
przechowywanych w jednej wspólnej strukturze danych (lista słowników).

Projekt został wykonany w ramach zaliczenia przedmiotu i spełnia wszystkie
wymagania określone w specyfikacji.

---

## Struktura danych
Każdy rekord w programie ma postać słownika:

```python
{
    "id": 1,
    "name": "Python od podstaw",
    "value": 39.99
}
