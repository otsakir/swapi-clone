import json

import pytest
from pathlib import Path
from django.core.management import call_command


@pytest.fixture
def tests_dir():
    return Path(__file__).parent  # make sure all.json fixture is found


@pytest.fixture
def load_all_entities(db, tests_dir):
    tests_dir = Path(__file__).parent  # make sure all.json fixture is found
    call_command("loaddata", f"{tests_dir}/data/all.json")


@pytest.fixture
def swapi_characters_json(tests_dir):
    with open(f'{tests_dir}/data/swapi_characters.json', 'rt') as f:
        characters_json = json.load(f)
        return characters_json


@pytest.fixture
def swapi_films_json(tests_dir):
    with open(f'{tests_dir}/data/swapi_films.json', 'rt') as f:
        films_json = json.load(f)
        return films_json


@pytest.fixture
def swapi_starships_json(tests_dir):
    with open(f'{tests_dir}/data/swapi_starships.json', 'rt') as f:
        starships_json = json.load(f)
        return starships_json

