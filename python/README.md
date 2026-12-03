# Advent of Code en Python

Dépendances gérées avec [uv](https://docs.astral.sh/uv/) (`pyproject.toml` à la racine).

## Lancer

Depuis la racine du dépôt :

```bash
uv run aoc.py            # lance le jour courant, le crée depuis template.py s'il n'existe pas
uv run aoc.py 2025 3     # un jour précis
```

## Spécificités

- Chaque jour vit dans `python/<année>/<jour>/main.py` (anciennes années :
  `python/<année>/day<jour>/day<jour>.py`).
- **Input** : `get_input_content(__file__)` (dans `download_input.py`) télécharge `input.txt`
  dans le dossier du jour avec le `SESSION_ID` du `.env` à la racine, puis le renvoie découpé
  en lignes.
- **Exemple** : coller l'énoncé dans `test_input` du `main.py` ; s'il n'est pas vide, il remplace
  l'input.
