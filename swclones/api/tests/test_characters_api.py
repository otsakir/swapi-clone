from rest_framework.test import APIClient
import pytest


def test_characters_list(load_all_entities):
    client = APIClient()
    response = client.get(f'/api/characters')
    assert response.status_code == 200
    assert response.data['count'] == 82


def test_characters_detail(load_all_entities):
    client = APIClient()
    response = client.get(f'/api/characters/1')
    assert response.status_code == 200
    data = response.data
    # superficial test for actual content
    assert 'hair_color' in data


def test_characters_detail_notexist(load_all_entities):
    client = APIClient()
    response = client.get('/api/characters/999999')
    assert response.status_code == 404


def test_characters_search(load_all_entities):
    client = APIClient()
    response = client.get('/api/characters?search=luke')
    assert response.status_code == 200
    assert response.data['count'] == 1
    assert response.data['results'][0]['name'] == 'Luke Skywalker'
