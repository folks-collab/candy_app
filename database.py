from s_taper import Taper
from s_taper.consts import *


DB_PATH = "candies.db"
TABLE_NAME = "candies"

CANDIES_SCHEME = {
    "appearance": TEXT,
    "fragility": TEXT,
    "density": TEXT,
    "filling_taste": TEXT,
    "glaze_taste": TEXT,
    "crispy_wafer": INT,
    "score": INT,
}


def get_table() -> Taper:
    return Taper(TABLE_NAME, DB_PATH).create_table(CANDIES_SCHEME)


def save_candy(
    appearance: str,
    fragility: str,
    density: str,
    filling_taste: str,
    glaze_taste: str,
    crispy_wafer: bool,
    score: int,
) -> None:
    table = get_table()
    table.write(
        values=[
            appearance,
            fragility,
            density,
            filling_taste,
            glaze_taste,
            int(crispy_wafer),
            int(score),
        ]
    )


def get_best_candy() -> tuple | None:
    table = get_table()
    rows = table.read_all()
    if not rows:
        return None
    return max(rows, key=lambda row: row[6])