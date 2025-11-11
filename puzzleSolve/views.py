from django.shortcuts import render
from django.http import JsonResponse
from .models import Puzzle
import random

# Create your views here.
def index(request):
    """Main page that loads the HTML board."""
    return render(request, "puzzleSolve/index.html")

def get_puzzle(request):
    """Return a random puzzle from the database."""
    puzzle = random.choice(Puzzle.objects.all())
    return JsonResponse({
        "fen": puzzle.fen,
        "solution": puzzle.solution,
#       "description": puzzle.description,
#       "themes" : puzzle.themes,
#       "id" : puzzle.puzzleId,
    })
