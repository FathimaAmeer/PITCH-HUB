from django.core.management.base import BaseCommand
from pitches.models import Pitch
import joblib
import numpy as np

class Command(BaseCommand):
    help = "Update AI scores for all pitches using trained ML model (scaled 0–10)"

    def handle(self, *args, **options):
        try:
            # Load trained model + vectorizer
            model = joblib.load("ml_models/amazon_random_category_model.pkl")  # replace if you have a separate scoring model
            vectorizer = joblib.load("ml_models/amazon_random_vectorizer.pkl")

        except Exception as e:
            self.stderr.write(self.style.ERROR(f"❌ Failed to load model/vectorizer: {e}"))
            return

        self.stdout.write("🔄 Updating AI scores for all pitches (scaled 0–10)...")

        pitches = Pitch.objects.all()
        total = pitches.count()
        updated = 0

        for pitch in pitches:
            try:
                # Combine title + description
                text = f"{pitch.title} {pitch.description}"
                X = vectorizer.transform([text])
                score = model.predict_proba(X)

                # Take max probability and scale to 0–10
                ai_score = float(np.max(score) * 10)

                pitch.ai_score = round(ai_score, 2)
                pitch.save(update_fields=["ai_score"])
                updated += 1

            except Exception as e:
                self.stderr.write(f"⚠️ Error scoring pitch {pitch.id}: {e}")

        self.stdout.write(self.style.SUCCESS(f"✅ Done! Updated {updated}/{total} pitches with AI scores (0–10 scale)."))
