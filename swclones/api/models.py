from django.contrib.contenttypes.fields import GenericRelation, GenericForeignKey
from django.contrib.contenttypes.models import ContentType
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Vote(models.Model):
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveBigIntegerField()
    content_object = GenericForeignKey("content_type", "object_id")

    class Meta:
        indexes = [
            models.Index(fields=["content_type", "object_id"]),
        ]


class Film(models.Model):
    external_id = models.IntegerField()
    title = models.CharField(max_length=100)
    episode_id = models.IntegerField()
    opening_crawl = models.TextField()
    director = models.CharField(max_length=100)
    producer = models.CharField(max_length=100)
    release_date = models.DateField()

    created = models.DateTimeField()
    edited = models.DateTimeField()

    characters = models.ManyToManyField('Character', related_name='films')
    starships = models.ManyToManyField('Starship', related_name='films')

    votes = GenericRelation(Vote)


class Character(models.Model):
    external_id = models.IntegerField()
    name = models.CharField(max_length=100)
    height = models.CharField(max_length=10)
    mass = models.CharField(max_length=10)
    hair_color = models.CharField(max_length=50)
    skin_color = models.CharField(max_length=50)
    eye_color = models.CharField(max_length=50)
    birth_year = models.CharField(max_length=10)
    gender = models.CharField(max_length=10)

    created = models.DateTimeField()
    edited = models.DateTimeField()

    # films - MxN relation
    starships = models.ManyToManyField('Starship', related_name='pilots', blank=True)

    votes = GenericRelation(Vote)


class Starship(models.Model):
    external_id = models.IntegerField()
    name = models.CharField(max_length=50)
    model = models.CharField(max_length=50)
    manufacturer = models.CharField(max_length=50)
    cost_in_credits = models.CharField(max_length=20)
    length = models.CharField(max_length=20)
    max_atmosphering_speed = models.CharField(max_length=20)
    crew = models.CharField(max_length=20)
    passengers = models.CharField(max_length=20)
    cargo_capacity = models.CharField(max_length=20)
    consumables = models.CharField(max_length=20)
    hyperdrive_rating = models.CharField(max_length=10)
    mglt = models.CharField(max_length=20)
    starship_class = models.CharField(max_length=50)

    created = models.DateTimeField()
    edited = models.DateTimeField()

    votes = GenericRelation(Vote)


