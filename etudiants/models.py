from django.db import models

class Etudiant(models.Model):
    nom = models.CharField(max_length=60)
    prenom = models.CharField(max_length=60)
    email= models.EmailField(max_length=100, unique=True)

    def __str__(self):
        return f"{self.nom} {self.prenom} ({self.email})"


