import re
from os import getenv
from os.path import abspath, basename, dirname, exists

import requests
from dotenv import load_dotenv

load_dotenv()


class InputDownloadError(Exception):
    """Impossible de récupérer l'input du jour."""


def get_input_content(file: str, split_by_lines: bool = True) -> list[str] | str:
    input_filename = 'input.txt'
    # Get input file if it doesn't already exist
    if not exists(input_filename):
        # Get day and year from path of the file
        day = basename(dirname(abspath(file)))
        day = int(re.findall(r'\d+', day)[0])
        year = basename(dirname(dirname(abspath(file))))
        session_id = getenv('SESSION_ID')
        if not session_id:
            raise InputDownloadError("La variable d'environnement SESSION_ID n'est pas définie.")
        response = requests.get(
            f'https://adventofcode.com/{year}/day/{day}/input',
            cookies={'session': session_id},
            headers={'User-Agent': 'github.com/benbb96/adventofcode by benbb96@gmail.com'}
        )
        print(f'Download {input_filename}: {response.status_code} [{response.reason}]')
        if response.status_code == 200:
            with open(input_filename, 'w') as f:
                f.write(response.text)
        else:
            print(response.text)
            raise InputDownloadError(f"Impossible de télécharger l'input. Erreur {response.status_code}")

    # Read content of the input and create a list of the striped lines
    with open(input_filename, 'r') as f:
        if split_by_lines:
            return f.read().splitlines()
        else:
            return f.read().strip()