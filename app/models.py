from django.db import models

class Recurs(models.Model):
    CATEGORIES = [('DOC', 'Document'), ('VID', 'Video'), ('WEB', 'Web')]
    titol = models.CharField(max_length=200)
    descripcio = models.TextField()
    categoria = models.CharField(max_length=3, choices=CATEGORIES)
    url = models.URLField()

    def __str__(self):
        return self.titol
