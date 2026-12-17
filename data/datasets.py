import json
from pathlib import Path


data_dir = Path(__file__).resolve().parent

stop_words = set((data_dir / "stopwords.txt").read_text(encoding="utf-8").splitlines())

with (data_dir / "movies.json").open(encoding="utf-8") as file:
    movies = json.load(file)["movies"]



from pathlib import Path


data_dir = Path(__file__).resolve().parent

stop_words = set((data_dir / "stopwords.txt").read_text(encoding="utf-8").splitlines())

