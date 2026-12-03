//! Outils partagés entre les jours : récupération de l'input.

use std::fs;
use std::path::PathBuf;

const USER_AGENT: &str = "github.com/benbb96/adventofcode by benbb96@gmail.com";

/// Renvoie l'input du jour, en le téléchargeant au premier appel.
///
/// Le fichier est mis en cache dans `rust/inputs/<year>/<day>.txt` (ignoré par git).
/// Le cookie de session est lu dans la variable `SESSION_ID` du `.env` à la racine du dépôt.
pub fn input(year: u16, day: u8) -> String {
    let root = PathBuf::from(env!("CARGO_MANIFEST_DIR"));
    let path = root.join(format!("inputs/{year}/{day:02}.txt"));

    if !path.exists() {
        let content = download(year, day, &root);
        fs::create_dir_all(path.parent().unwrap()).expect("création du dossier inputs");
        fs::write(&path, content).expect("écriture de l'input");
    }

    fs::read_to_string(&path).expect("lecture de l'input")
}

fn download(year: u16, day: u8, root: &std::path::Path) -> String {
    // Le .env est à la racine du dépôt, partagé avec la partie Python
    let _ = dotenvy::from_path(root.join("../.env"));
    let session = std::env::var("SESSION_ID")
        .expect("la variable SESSION_ID n'est pas définie (voir le .env à la racine)");

    let url = format!("https://adventofcode.com/{year}/day/{day}/input");
    println!("Téléchargement de {url}");
    ureq::get(&url)
        .header("Cookie", &format!("session={session}"))
        .header("User-Agent", USER_AGENT)
        .call()
        .unwrap_or_else(|e| panic!("impossible de télécharger l'input : {e}"))
        .body_mut()
        .read_to_string()
        .expect("lecture de la réponse")
}
