from django.core.management.base import BaseCommand
from pitches.models import Pitch
import joblib
import numpy as np

class Command(BaseCommand):
    help = "Update AI scores for all pitches using trained ML model"

    def handle(self, *args, **options):
        try:
            # Load trained model + vectorizer
            model = joblib.load("ml_models/amazon_random_category_model.pkl")  # replace with your AI scoring model path
            vectorizer = joblib.load("ml_models/amazon_random_vectorizer.pkl")  # replace with your vectorizer path

        except Exception as e:
            self.stderr.write(self.style.ERROR(f"❌ Failed to load model/vectorizer: {e}"))
            return

        self.stdout.write("🔄 Updating AI scores for all pitches...")

        pitches = Pitch.objects.all()
        total = pitches.count()
        updated = 0

        for pitch in pitches:
            try:
                # Use title + description together
                text = f"{pitch.title} {pitch.description}"
                X = vectorizer.transform([text])
                score = model.predict_proba(X)  # probabilities

                # Example: take max probability * 100 as "AI score"
                ai_score = float(np.max(score) * 100)

                pitch.ai_score = round(ai_score, 2)
                pitch.save(update_fields=["ai_score"])
                updated += 1

            except Exception as e:
                self.stderr.write(f"⚠️ Error scoring pitch {pitch.id}: {e}")

        self.stdout.write(self.style.SUCCESS(f"✅ Done! Updated {updated}/{total} pitches with AI scores."))
