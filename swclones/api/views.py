from django.contrib.contenttypes.models import ContentType
from django.http import Http404
from rest_framework.viewsets import ModelViewSet, GenericViewSet
from rest_framework.mixins import ListModelMixin, RetrieveModelMixin, CreateModelMixin, DestroyModelMixin
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import filters, status
from django.db import transaction
from .services import SwapiImporter
from .models import Film, Character, Starship, Vote
from api.serializers.restapi import CharacterSerializer, FilmSerializer, StarshipSerializer, VoteSerializer
from django.conf import settings
import re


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


class VoteViewSet(ListModelMixin, RetrieveModelMixin, CreateModelMixin, DestroyModelMixin, GenericViewSet):
    queryset = Vote.objects.all()
    serializer_class = VoteSerializer
    BASENAME_TO_GENERIC_MODEL = re.compile('^vote-(.*)$')

    def get_queryset(self):
        match = self.BASENAME_TO_GENERIC_MODEL.match(self.basename)
        model_name = match.group(1)
        content_type = ContentType.objects.get_by_natural_key('api', model_name)
        try:
            parent_votes = content_type.model_class().objects.get(pk=self.kwargs['parent_pk']).votes.all()
            return parent_votes

        except (Starship.DoesNotExist, Film.DoesNotExist, Character.DoesNotExist) as e:
            raise Http404("Parent object not found")

    def create(self, request, *args, **kwargs):
        match = self.BASENAME_TO_GENERIC_MODEL.match(self.basename)
        model_name = match.group(1)
        content_type = ContentType.objects.get_by_natural_key('api', model_name)
        try:
            parent_object = content_type.model_class().objects.get(pk=self.kwargs['parent_pk'])

            vote_serializer = VoteSerializer(data=request.data)
            vote_serializer.is_valid(raise_exception=True)

            vote = Vote(content_object=parent_object, **request.data)
            vote.save()
            return Response(vote_serializer.validated_data, status.HTTP_201_CREATED)

        except (Starship.DoesNotExist, Film.DoesNotExist, Character.DoesNotExist) as e:
            raise Http404("Parent object not found")