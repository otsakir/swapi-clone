from django.http import HttpResponse
from django.shortcuts import render

from .services import SwapiImporter


def clone_data(request):
    print("in clone_data")

    importer = SwapiImporter()

    importer.import_films()
    importer.import_characters()
    importer.import_starships()

    return HttpResponse()
