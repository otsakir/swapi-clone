import responses
import json
from api.services import SwapiImporter
from api.models import Film, Character, Starship


@responses.activate
def test_characters_import(tests_dir, db):
    characters_json = None
    with open(f'{tests_dir}/data/swapi_characters.json', 'rt') as f:
        characters_json = json.load(f)

    responses.add(
        responses.GET,
        "https://swapi.info/api/people",
        json=characters_json,
        status=200,
    )

    # fetch from mocked swapi and deserialize
    importer = SwapiImporter()
    validated_characters = importer.fetch_characters()
    assert len(validated_characters) == 82
    assert validated_characters[0]['name'] == 'Luke Skywalker'

    # import into db
    importer.import_characters(validated_characters)
    assert Character.objects.count() == 82


@responses.activate
def test_films_import(tests_dir, db):
    films_json = None
    with open(f'{tests_dir}/data/swapi_films.json', 'rt') as f:
        films_json = json.load(f)

    responses.add(
        responses.GET,
        "https://swapi.info/api/films",
        json=films_json,
        status=200,
    )

    # fetch from mocked swapi and deserialize
    importer = SwapiImporter()
    validated_films = importer.fetch_films()
    assert len(validated_films) == 6
    assert validated_films[0]['title'] == 'A New Hope'

    # import into db
    importer.import_films(validated_films)
    assert Film.objects.count() == 6


@responses.activate
def test_starships_import(tests_dir, db):
    starships_json = None
    with open(f'{tests_dir}/data/swapi_starships.json', 'rt') as f:
        starships_json = json.load(f)

    responses.add(
        responses.GET,
        "https://swapi.info/api/starships",
        json=starships_json,
        status=200,
    )

    # fetch from mocked swapi and deserialize
    importer = SwapiImporter()
    validated_starships = importer.fetch_starships()
    assert len(validated_starships) == 36
    assert validated_starships[0]['name'] == 'CR90 corvette'

    # import into db
    importer.import_starships(validated_starships)
    assert Starship.objects.count() == 36