import requests
from .serializers.swapi import SwapiFilmSerializer, SwapiCharacterSerializer, SwapiStarshipSerializer
from .models import Film, Character, Starship


class SwapiImporter:

    base_url = 'https://swapi.info/api'

    def cleardb(self):
        Starship.objects.all().delete()
        Character.objects.all().delete()
        Film.objects.all().delete()

    def fetch_films(self):
        """Fetch films information from SWAPI and perform initial processing
        Returns:
            list: a dictionary list with all important fields and swapi urls converted to integer ids
        """
        url = f'{self.base_url}/films'
        response = requests.get(url)
        response.raise_for_status() # TODO
        data = response.json()
        return self.deserialize_films(data)

    def deserialize_films(self, data):
        validated_films_data = []
        for film_data in data:
            film_serializer = SwapiFilmSerializer(data=film_data)
            film_serializer.is_valid(raise_exception=False)
            validated_films_data.append(film_serializer.validated_data)

        return validated_films_data

    def import_films(self, validated_films_data):

        for film_data in validated_films_data:
            data_copy = film_data.copy()
            # we'll deal with relations later on
            data_copy.pop('characters')
            data_copy.pop('starships')
            film = Film(**data_copy)
            film.save()

        return len(validated_films_data)

    def fetch_characters(self):
        """Fetch character information from SWAPI and perform initial processing
        Returns:
            list: a dictionary list with all important fields and swapi urls converted to integer ids
        """
        url = f'{self.base_url}/people'
        response = requests.get(url)
        response.raise_for_status() # TODO
        data = response.json()
        return self.deserialize_characters(data)

    def deserialize_characters(self, data):
        validated_characters_data = []
        for character_data in data:
            character_serializer = SwapiCharacterSerializer(data=character_data)
            character_serializer.is_valid(raise_exception=False)
            validated_characters_data.append(character_serializer.validated_data)

        return validated_characters_data

    def import_characters(self, validated_characters_data):

        for character_data in validated_characters_data:
            data_copy = character_data.copy()
            # we'll deal with relations later on
            data_copy.pop('films')
            data_copy.pop('starships')
            character = Character(**data_copy)
            character.save()

        return len(validated_characters_data)

    def fetch_starships(self):
        """Fetch starship information from SWAPI and perform initial processing
        Returns:
            list: a dictionary list with all important fields and swapi urls converted to integer ids
        """
        url = f'{self.base_url}/starships'
        response = requests.get(url)
        response.raise_for_status() # TODO
        data = response.json()
        return self.deserialize_starships(data)

    def deserialize_starships(self, data):
        validated_starships_data = []
        for starship_data in data:
            starship_serializer = SwapiStarshipSerializer(data=starship_data)
            starship_serializer.is_valid(raise_exception=True)
            validated_starships_data.append(starship_serializer.validated_data)

        return validated_starships_data

    def import_starships(self, validated_starships_data):

        for starship_data in validated_starships_data:
            data_copy = starship_data.copy()
            # we'll deal with relations later on
            data_copy.pop('films')
            data_copy.pop('pilots')
            starship = Starship(**data_copy)
            starship.save()

        return len(validated_starships_data)

    def relate_films_with_characters(self, validated_films_data):
        for validated_film in validated_films_data:
            external_film_id = validated_film['external_id']
            film = Film.objects.get(external_id=external_film_id)
            film_characters = Character.objects.filter(external_id__in=validated_film['characters'])
            film.characters.add(*film_characters)

    def relate_films_with_starships(self, validated_films_data):
        for validated_film in validated_films_data:
            external_film_id = validated_film['external_id']
            film = Film.objects.get(external_id=external_film_id)
            film_starships = Starship.objects.filter(external_id__in=validated_film['starships'])
            film.starships.add(*film_starships)

    def relate_characters_with_starships(self, validated_characters_data):
        for validated_character in validated_characters_data:
            external_character_id = validated_character['external_id']
            character = Character.objects.get(external_id=external_character_id)
            character_starships = Starship.objects.filter(external_id__in=validated_character['starships'])
            character.starships.add(*character_starships)
