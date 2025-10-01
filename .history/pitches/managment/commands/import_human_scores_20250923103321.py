# pitches/management/commands/import_human_scores.py
import pandas as pd
from django.core.management.base import BaseCommand
from pitches.models import Pitch

class Command(BaseCommand):
    help = "Import human scores from CSV into Pitch model"

    def add_arguments(self, parser):
        parser.add_argument(
            '--csv',
            type=str,
            default='data/pitches_ready_for_labeling.csv',
            help='Path to CSV file containing human scores'
        )

    def handle(self, *args, **options):
        csv_path = options['csv']
        self.stdout.write(f"📂 Loading scores from {csv_path} ...")

        df = pd.read_csv(csv_path)

        updated = 0
        skipped = 0

        for _, row in df.iterrows():
            title = str(row['title']).strip()
            human_score = row.get('human_score', None)

            if pd.isna(human_score):
                skipped += 1
                continue

            # Try to match pitch by title
            pitch = Pitch.objects.filter(title__iexact=title).first()
            if pitch:
                pitch.human_score = float(human_score)
                pitch.save(update_fields=['human_score'])
                updated += 1
                self.stdout.write(f"✔ Updated {pitch.title} -> {human_score}")
            else:
                skipped += 1

        self.stdout.write(self.style.SUCCESS(
            f"✅ Import finished: {updated} pitches updated, {skipped} skipped."
        ))
