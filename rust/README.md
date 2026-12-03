# Advent of Code en Rust

Un seul crate Cargo (`aoc`) : chaque jour est un binaire indépendant, la bibliothèque partagée
ne fait que récupérer l'input.

```
rust/
├── src/lib.rs         # aoc::input(year, day) : télécharge et met en cache l'input
├── src/bin/2026_03.rs # un fichier par jour, nommé <année>_<jour>
├── template.rs        # modèle copié pour chaque nouveau jour
├── new-day.sh         # crée un jour à partir du modèle
└── inputs/            # inputs téléchargés (ignorés par git)
```

## Lancer

Depuis le dossier `rust/` :

```bash
./new-day.sh                        # crée le jour courant (heure de New York)
./new-day.sh 3 2026                 # ou un jour précis
cargo test --bin 2026_03            # teste sur l'exemple de l'énoncé
cargo run --release --bin 2026_03   # lance sur l'input
```

## Spécificités

- **Input** : téléchargé au premier `cargo run` avec le `SESSION_ID` du `.env` à la racine du
  dépôt (le même que pour Python), puis lu depuis `inputs/<année>/<jour>.txt`.
- **Exemple** : il se colle dans la constante `EXAMPLE` du module de tests, en bas du fichier
  du jour. Mets la réponse attendue dans l'`assert_eq!` avant de coder : `cargo test` devient
  le juge.
- **Types** : `part1` et `part2` renvoient un `u64` ; change le type si le puzzle le demande
  (nombres négatifs, réponse textuelle…).
- **`--release`** : à utiliser pour l'input réel, le mode debug peut être des dizaines de fois
  plus lent sur les puzzles gourmands.
- **Compilation** : limitée à 4 jobs dans `.cargo/config.toml` pour ne pas saturer la machine.
- **Éditeur** : l'extension rust-analyzer de VS Code détecte `rust/Cargo.toml`.
