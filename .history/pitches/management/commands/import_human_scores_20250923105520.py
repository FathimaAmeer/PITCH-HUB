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
        self.stdout.write(f"📥 Loading scores from {csv_path} ...")

        df = pd.read_csv(csv_path)

        updated = 0
        for _, row in df.iterrows():
            title = str(row['title']).strip()
            score = row.get('human_score')

            if pd.notna(score):
                try:
                    pitch = Pitch.objects.filter(title__iexact=title).first()
                    if pitch:
                        pitch.human_score = float(score)
                        pitch.save(update_fields=['human_score'])
                        updated += 1
                except Exception as e:
                    self.stderr.write(f"⚠️ Error updating {title}: {e}")

        self.stdout.write(self.style.SUCCESS(f"✅ Updated {updated} pitches with human scores."))
