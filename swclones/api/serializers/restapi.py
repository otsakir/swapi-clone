from rest_framework import serializers
from api.models import Character, Film, Starship, Vote


class SwapiLinkField(serializers.ReadOnlyField):

    swapi_base_url = 'https://swapi.info/api'

    def __init__(self, entity_name, **kwargs):
        super().__init__(**kwargs)
        self.entity_name = entity_name

    def to_representation(self, value):
        if value is None:
            return value

        return f'{self.swapi_base_url}/{self.entity_name}/{value}'


class CharacterSerializer(serializers.HyperlinkedModelSerializer):

    external_url = SwapiLinkField('people', source='external_id')

    class Meta:
        model = Character
        fields = ['id', 'external_url', 'name', 'height', 'mass', 'hair_color', 'skin_color', 'eye_color', 'birth_year',
                  'gender', 'created', 'edited', 'starships', 'films']


class FilmSerializer(serializers.HyperlinkedModelSerializer):

    external_url = SwapiLinkField('films', source='external_id')

    class Meta:
        model = Film
        fields = ['id', 'external_url', 'title', 'episode_id', 'opening_crawl', 'director', 'producer', 'release_date', 'created',
                  'edited', 'characters', 'starships']


class StarshipSerializer(serializers.HyperlinkedModelSerializer):

    external_url = SwapiLinkField('starships', source='external_id')

    class Meta:
        model = Starship
        fields = ['id', 'external_url', 'name', 'model', 'manufacturer', 'cost_in_credits', 'length', 'max_atmosphering_speed', 'crew',
                  'passengers', 'cargo_capacity', 'consumables', 'hyperdrive_rating', 'mglt', 'starship_class',
                  'created', 'edited', 'pilots', 'films']

class VoteSerializer(serializers.ModelSerializer):

    class Meta:
        model = Vote
        fields = ['id', 'rating']

