from django.core.management.base import BaseCommand

class Command(BaseCommand):
    help = "Test command to confirm Django sees custom commands"

    def handle(self, *args, **options):
        self.stdout.write("✅ Hello, Django sees me!")
