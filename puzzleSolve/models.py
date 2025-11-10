from django.db import models

# Create your models here.
class Puzzle(models.Model):
    fen = models.CharField(max_length=100)  
    solution = models.JSONField()           # in UCI
    description = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.description or self.fen