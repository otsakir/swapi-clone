from django.http import HttpResponse
from rest_framework.viewsets import ModelViewSet
from .services import SwapiImporter
from .models import Film, Character, Starship
from api.serializers.restapi import CharacterSerializer, FilmSerializer, StarshipSerializer
from rest_framework import filters


def clone_data(request):
    print("in clone_data")

    importer = SwapiImporter()

    # delete everything
    importer.cleardb()

    # import films standalone
    validated_films_data = importer.fetch_films()
    importer.import_films(validated_films_data)

    # import characters standalone
    validated_characters_data = importer.fetch_characters()
    importer.import_characters(validated_characters_data)

    # import starships standalone
    validated_starships_data = importer.fetch_starships()
    importer.import_starships(validated_starships_data)

    # relate films with characters
    importer.relate_films_with_characters(validated_films_data)

    # another pass (for clarity) to relate films with starships
    importer.relate_films_with_starships(validated_films_data)

    # relate characters with starships
    importer.relate_characters_with_starships(validated_characters_data)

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
