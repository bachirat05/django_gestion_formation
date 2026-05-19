from django.db import models

class Formation (models.Model):
    titre = models.CharField(max_length=100)
    duree = models.IntegerField()
    prix = models.FloatField()
