import csv
from django.core.management.base import BaseCommand
from puzzleSolve.models import Puzzle

class Command(BaseCommand):
    help = "Import large puzzle CSV lazily (streaming, low-memory)"

    def add_arguments(self, parser):
        parser.add_argument("csv_path", type=str)
        parser.add_argument("--limit", type=int, default=None, help="Number of rows to import")
        parser.add_argument("--offset", type=int, default=0, help="Rows to skip before importing")
        parser.add_argument("--batch-size", type=int, default=5000)
        parser.add_argument("--minmoves", type=int, default=None, help="Minimum number of moves in solution")

    def handle(self, *args, **opts):
        path = opts["csv_path"]
        limit = opts["limit"]
        offset = opts["offset"]
        batch_size = opts["batch_size"]
        minmoves = opts["minmoves"]

        batch = []
        imported = 0

        self.stdout.write(self.style.SUCCESS(
            f"Importing from {path} (offset={offset}, limit={limit})..."
        ))

        with open(path, "r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)

            # --- Skip rows up to offset ---
            for _ in range(offset):
                try:
                    next(reader)
                except StopIteration:
                    self.stdout.write(self.style.WARNING("Offset beyond end of file."))
                    return

            # --- Start lazy import ---
            for i, row in enumerate(reader, start=offset+1):

                # Stop if limit reached
                if limit is not None and imported >= limit:
                    break

                puzzle = Puzzle(
                    puzzleId=row["PuzzleId"],
                    fen=row["FEN"],
                    solution=row["Moves"].split(),
                    themes=row["Themes"].split(",") if row["Themes"] else [],
                    description=None,
                    pgn=[]
                    
                    #eventually add gameURL
                    #gameURL=row["GameURL"] if "GameURL" in row else None
                )
                if minmoves and len(puzzle.solution) < minmoves:
                    continue
                batch.append(puzzle)
                imported += 1

                # Bulk insert if batch full
                if len(batch) >= batch_size:
                    Puzzle.objects.bulk_create(batch, ignore_conflicts=True)
                    batch.clear()
                    self.stdout.write(f"{imported:,} rows processed...")

            # Insert remaining rows
            if batch:
                Puzzle.objects.bulk_create(batch, ignore_conflicts=True)

        self.stdout.write(self.style.SUCCESS(f"Import complete! Imported {imported:,} rows."))
