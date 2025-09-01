from django.http import HttpResponse
from rest_framework.viewsets import ModelViewSet
from .services import SwapiImporter
from .models import Film, Character, Starship
from api.serializers.restapi import CharacterSerializer, FilmSerializer, StarshipSerializer
from rest_framework import filters


def clone_data(request):
    print("in clone_data")

    importer = SwapiImporter()

    validated_films_data = importer.fetch_films()
    importer.import_films(validated_films_data)

    validated_characters_data = importer.fetch_characters()
    importer.import_characters(validated_characters_data)

    validated_starships_data = importer.fetch_starships()
    importer.import_starships(validated_starships_data)

    # relate films with characters
    for validated_film in validated_films_data:
        external_film_id = validated_film['external_id']
        film = Film.objects.get(external_id=external_film_id)
        film_characters = Character.objects.filter(external_id__in=validated_film['characters'])
        film.characters.add(*film_characters)

    # another pass (for clarity) to relate films with starships
    for validated_film in validated_films_data:
        external_film_id = validated_film['external_id']
        film = Film.objects.get(external_id=external_film_id)
        film_starships = Starship.objects.filter(external_id__in=validated_film['starships'])
        film.starships.add(*film_starships)

    # relate characters with starships
    for validated_character in validated_characters_data:
        external_character_id = validated_character['external_id']
        character = Character.objects.get(external_id=external_character_id)
        character_starships = Starship.objects.filter(external_id__in=validated_character['starships'])
        character.starships.add(*character_starships)

    return HttpResponse()


class CharacterViewSet(ModelViewSet):
    queryset = Character.objects.all()
    serializer_class = CharacterSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['name']


class FilmViewSet(ModelViewSet):
    queryset = Film.objects.all()
    serializer_class = FilmSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['title']


class StarshipViewSet(ModelViewSet):
    queryset = Starship.objects.all()
    serializer_class = StarshipSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['name']
