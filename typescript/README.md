# Advent of Code en TypeScript

Exécuté avec [Bun](https://bun.sh), utilisé pour l'édition 2023.

## Lancer

```bash
bun install                     # une fois, dans typescript/
cd typescript/2023/01 && bun run main.ts
```

## Spécificités

- Chaque jour vit dans `typescript/<année>/<jour>/main.ts`, à partir de `template.ts`.
- **Input** : pas de téléchargement automatique ; le fichier `input` (ou `example`) est lu dans
  le dossier courant via `Bun.file`, il faut donc lancer depuis le dossier du jour.
- `utils.ts` regroupe les fonctions communes (extraction des nombres, PPCM…).
