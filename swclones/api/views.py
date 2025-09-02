from rest_framework.viewsets import ModelViewSet
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import filters, status
from django.db import transaction
from .services import SwapiImporter
from .models import Film, Character, Starship
from api.serializers.restapi import CharacterSerializer, FilmSerializer, StarshipSerializer
from django.conf import settings


class ImportSwapiView(APIView):

    def post(self, request, format=None):

        importer = SwapiImporter()

        try:
            with transaction.atomic():
                # delete everything
                importer.cleardb()

                # import films standalone
                validated_films_data = importer.fetch_films()
                films_count = importer.import_films(validated_films_data)

                # import characters standalone
                validated_characters_data = importer.fetch_characters()
                characters_count = importer.import_characters(validated_characters_data)

                # import starships standalone
                validated_starships_data = importer.fetch_starships()
                starships_count = importer.import_starships(validated_starships_data)

                # relate films with characters
                importer.relate_films_with_characters(validated_films_data)

                # another pass (for clarity) to relate films with starships
                importer.relate_films_with_starships(validated_films_data)

                # relate characters with starships
                importer.relate_characters_with_starships(validated_characters_data)

                return Response({
                    'films': films_count,
                    'characters': characters_count,
                    'starships': starships_count
                }, status=status.HTTP_201_CREATED)

        except Exception as e:
            if settings.DEBUG:
                raise e

            error_str = e.__str__()
            return Response({
                'detail': f'swapi import failed: {error_str}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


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
