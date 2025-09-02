from rest_framework.test import APIClient
import pytest


def test_starships_list(load_all_entities):
    client = APIClient()
    response = client.get('/api/starships')
    assert response.status_code == 200
    assert response.data['count'] == 36


def test_starships_detail(load_all_entities):
    client = APIClient()
    response = client.get('/api/starships/1')
    assert response.status_code == 200
    data = response.data
    # starship-specific field
    assert 'max_atmosphering_speed' in data


def test_starships_detail_notexist(load_all_entities):
    client = APIClient()
    response = client.get('/api/films/999999')
    assert response.status_code == 404


def test_starships_search(load_all_entities):
    client = APIClient()
    response = client.get('/api/starships?search=corvette')
    assert response.status_code == 200
    assert response.data['count'] == 1
    assert response.data['results'][0]['name'] == 'CR90 corvette'


def test_starships_votes(load_all_entities):
    client = APIClient()
    response = client.post('/api/starships/1/votes/', {'rating': 3}, format='json')
    assert response.status_code == 201
    response = client.get('/api/starships/1/votes/')
    assert response.data['count'] == 1
    vote_id = response.data['results'][0]['id']
    response = client.delete(f'/api/starships/1/votes/{vote_id}/')
    assert response.status_code == 204