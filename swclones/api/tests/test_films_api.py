import pytest
from rest_framework.test import APIClient


def test_films_list(load_all_entities):
    client = APIClient()
    response = client.get(f'/api/films')
    assert response.status_code == 200
    assert response.data['count'] == 6


def test_films_detail(load_all_entities):
    client = APIClient()
    response = client.get(f'/api/films/1')
    assert response.status_code == 200
    data = response.data
    # sample film field
    assert 'producer' in data


def test_films_detail_notexist(load_all_entities):
    client = APIClient()
    response = client.get('/api/films/999999')
    assert response.status_code == 404


def test_films_search(load_all_entities):
    client = APIClient()
    response = client.get('/api/films?search=hope')
    assert response.status_code == 200
    assert response.data['count'] == 1
    assert response.data['results'][0]['title'] == 'A New Hope'



