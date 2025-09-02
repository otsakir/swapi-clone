from django.urls import path
from .views import ImportSwapiView, CharacterViewSet, FilmViewSet, StarshipViewSet, VoteViewSet
from rest_framework.routers import SimpleRouter, Route
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView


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

voteRouter = SimpleRouter()
voteRouter.register('characters/(?P<parent_pk>[^/.]+)/votes', VoteViewSet, basename='vote-character')
voteRouter.register('films/(?P<parent_pk>[^/.]+)/votes', VoteViewSet, basename='vote-film')
voteRouter.register('starships/(?P<parent_pk>[^/.]+)/votes', VoteViewSet, basename='vote-starship')


urlpatterns = [
    path('admin/swapi', ImportSwapiView.as_view(), name='import-swapi'),
    path('schema/', SpectacularAPIView.as_view(), name='schema'),
    path('schema/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    # path('schema/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
] + router.urls + voteRouter.urls
