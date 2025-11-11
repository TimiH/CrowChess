from django.db import models

# Create your models here.
class Puzzle(models.Model):
    fen = models.CharField(max_length=100)
    solution = models.JSONField()  # List of UCI moves

    description = models.CharField(max_length=255, blank=True, null=True)
    themes = models.JSONField(default=list, blank=True, null=True)
    pgn = models.JSONField(blank=True, null=True, default=list)
    puzzleId = models.CharField(max_length=50, unique=True)
   
   
    def __str__(self):
        return self.description or self.fen