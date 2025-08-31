import requests
from .serializers.swapi import SwapiFilmSerializer, SwapiCharacterSerializer, SwapiStarshipSerializer
from .models import Film, Character, Starship


class SwapiImporter:

    base_url = 'https://swapi.info/api'

    def fetch_films(self):
        """Fetch films information from SWAPI and perform initial processing
        Returns:
            list: a dictionary list with all important fields and swapi urls converted to integer ids
        """
        url = f'{self.base_url}/films'
        response = requests.get(url)
        response.raise_for_status() # TODO
        data = response.json()

        validated_films_data = []
        for film_data in data:
            film_serializer = SwapiFilmSerializer(data=film_data)
            film_serializer.is_valid(raise_exception=False)

            validated_films_data.append(film_serializer.validated_data)

        return validated_films_data

    def import_films(self):

        validated_films_data = self.fetch_films()
        for film_data in validated_films_data:
            data_copy = film_data.copy()
            # we'll deal with relations later on
            data_copy.pop('characters')
            data_copy.pop('starships')
            external_id = data_copy.pop('url')
            film = Film(**data_copy, external_id=external_id)
            film.save()

    def fetch_characters(self):
        """Fetch character information from SWAPI and perform initial processing
        Returns:
            list: a dictionary list with all important fields and swapi urls converted to integer ids
        """
        url = f'{self.base_url}/people'
        response = requests.get(url)
        response.raise_for_status() # TODO
        data = response.json()

        validated_characters_data = []
        for character_data in data:
            character_serializer = SwapiCharacterSerializer(data=character_data)
            character_serializer.is_valid(raise_exception=False)

            validated_characters_data.append(character_serializer.validated_data)

        return validated_characters_data

    def import_characters(self):

        validated_characters_data = self.fetch_characters()
        for character_data in validated_characters_data:
            data_copy = character_data.copy()
            # we'll deal with relations later on
            data_copy.pop('films')
            data_copy.pop('starships')
            external_id = data_copy.pop('url')
            character = Character(**data_copy, external_id=external_id)
            character.save()

    def fetch_starships(self):
        """Fetch starship information from SWAPI and perform initial processing
        Returns:
            list: a dictionary list with all important fields and swapi urls converted to integer ids
        """
        url = f'{self.base_url}/starships'
        response = requests.get(url)
        response.raise_for_status() # TODO
        data = response.json()

        validated_starships_data = []
        for starship_data in data:
            starship_serializer = SwapiStarshipSerializer(data=starship_data)
            starship_serializer.is_valid(raise_exception=True)

            validated_starships_data.append(starship_serializer.validated_data)

        return validated_starships_data

    def import_starships(self):

        validated_starships_data = self.fetch_starships()
        for starship_data in validated_starships_data:
            data_copy = starship_data.copy()
            # we'll deal with relations later on
            data_copy.pop('films')
            data_copy.pop('pilots')
            external_id = data_copy.pop('url')
            starship = Starship(**data_copy, external_id=external_id)
            starship.save()
