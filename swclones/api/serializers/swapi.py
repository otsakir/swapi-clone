from rest_framework import serializers
import re

from rest_framework.exceptions import ValidationError

TRAILING_ID_PATTERN = re.compile('.*/([0-9]+)$')


class SwapiBaseSerializer(serializers.Serializer):

    created = serializers.DateTimeField()
    edited = serializers.DateTimeField()
    url = serializers.URLField(source='external_id')

    def validate_url(self, url):
        """Converts a SWAPI entity url to an integer identifier

        Example:
        https://swapi.info/api/films/1 -> 1

        """
        if (result := TRAILING_ID_PATTERN.match(url)) is None:
            raise ValidationError(f'Error parsing identifier from SWAPI url: {url}')
        return result.group(1)  # return external id

    def generic_url_list_validation(self, urls, list_name):
        ids = []
        for url in urls:
            result = TRAILING_ID_PATTERN.match(url)
            if not result:
                raise ValidationError(f'Error parsing identifier from SWAPI {list_name} url: {url}')
            identifier = int(result.group(1))
            ids.append(identifier)

        return ids


class SwapiFilmSerializer(SwapiBaseSerializer):

    title = serializers.CharField()
    episode_id = serializers.IntegerField()
    opening_crawl = serializers.CharField()
    director = serializers.CharField()
    producer = serializers.CharField()
    release_date = serializers.DateField()

    characters = serializers.ListField(child=serializers.URLField())
    starships = serializers.ListField(child=serializers.URLField())

    def validate_characters(self, urls):
        return self.generic_url_list_validation(urls, 'characters')

    def validate_starships(self, urls):
        return self.generic_url_list_validation(urls, 'starships')


class SwapiCharacterSerializer(SwapiBaseSerializer):

    name = serializers.CharField()
    height = serializers.CharField()
    mass = serializers.CharField()
    hair_color = serializers.CharField()
    skin_color = serializers.CharField()
    eye_color = serializers.CharField()
    birth_year = serializers.CharField()
    gender = serializers.CharField()

    # homeworld = models.CharField(max_length=100)  # TODO: copy the name of the home planet ?

    # starships - MxN relation
    starships = serializers.ListField(child=serializers.URLField())
    # films - MxN relation
    films = serializers.ListField(child=serializers.URLField())

    def validate_films(self, urls):
        return self.generic_url_list_validation(urls, 'films')

    def validate_starships(self, urls):
        return self.generic_url_list_validation(urls, 'starships')


class SwapiStarshipSerializer(SwapiBaseSerializer):

    name = serializers.CharField()
    model = serializers.CharField()
    manufacturer = serializers.CharField()
    cost_in_credits = serializers.CharField()
    length = serializers.CharField()
    max_atmosphering_speed = serializers.CharField()
    crew = serializers.CharField()
    passengers = serializers.CharField()
    cargo_capacity = serializers.CharField()
    consumables = serializers.CharField()
    hyperdrive_rating = serializers.CharField()
    MGLT = serializers.CharField(source='mglt')
    starship_class = serializers.CharField()

    # characters - MxN relation
    pilots = serializers.ListField(child=serializers.URLField())
    # films - MxN relation
    films = serializers.ListField(child=serializers.URLField())

    def validate_characters(self, urls):
        return self.generic_url_list_validation(urls, 'pilots')

    def validate_films(self, urls):
        return self.generic_url_list_validation(urls, 'films')
