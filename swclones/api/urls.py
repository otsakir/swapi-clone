from django.urls import path
from .views import clone_data, CharacterViewSet, FilmViewSet, StarshipViewSet
from rest_framework.routers import SimpleRouter, Route


class ReadOnlyRouter(SimpleRouter):
    routes = [
        Route(
            url=r'^{prefix}$',
            mapping={'get': 'list'},
            name='{basename}-list',
            detail=False,
            initkwargs={'suffix': 'List'}
        ),
        Route(
            url=r'^{prefix}/{lookup}$',
            mapping={'get': 'retrieve'},
            name='{basename}-detail',
            detail=True,
            initkwargs={'suffix': 'Instance'}
        ),
    ]


router = ReadOnlyRouter()
router.register('characters', CharacterViewSet)
router.register('films', FilmViewSet)
router.register('starships', StarshipViewSet)

urlpatterns = [
    path('api/clone/', clone_data, name='clone-data'),
] + router.urls
