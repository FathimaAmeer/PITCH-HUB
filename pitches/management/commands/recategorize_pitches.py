from django.core.management.base import BaseCommand
from django.db import transaction
from pitches.models import Pitch
from ml_models.load_amazon_model import predict_amazon_category

class Command(BaseCommand):
    help = "Assign categories to existing Pitches. Use --force to overwrite existing categories."

    def add_arguments(self, parser):
        parser.add_argument(
            "--force",
            action="store_true",
            help="Overwrite existing category values (even if non-empty)."
        )
        parser.add_argument(
            "--batch-size",
            type=int,
            default=200,
            help="How many pitches to update before printing progress (default 200)."
        )

    def handle(self, *args, **options):
        force = options["force"]
        batch_size = options["batch_size"]

        if force:
            qs = Pitch.objects.all().order_by("id")
        else:
            qs = Pitch.objects.filter(category__isnull=True).order_by("id")

        total = qs.count()
        if total == 0:
            self.stdout.write(self.style.NOTICE("No pitches to process."))
            return

        self.stdout.write(f"Processing {total} pitches (force={force}) ...")

        i = 0
        # Use iterator() to avoid loading all objects
        for pitch in qs.iterator():
            i += 1
            combined = f"{pitch.title} {pitch.description or ''}"
            try:
                new_cat = predict_amazon_category(combined)
            except Exception as e:
                self.stderr.write(f"Error predicting for pitch id={pitch.id}: {e}")
                continue

            # Only update if changed or force True
            if force or not pitch.category:
                # Use update for less overhead if you prefer:
                Pitch.objects.filter(pk=pitch.pk).update(category=new_cat)
            if i % batch_size == 0:
                self.stdout.write(f"{i}/{total} processed...")

        self.stdout.write(self.style.SUCCESS(f"Done. Processed {i} pitches."))
