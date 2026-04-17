from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

User = get_user_model()

class Command(BaseCommand):
    help = 'Populate the database with test users for OctoFit Tracker.'

    def handle(self, *args, **options):
        users = [
            {"username": "alice", "email": "alice@example.com", "password": "password123"},
            {"username": "bob", "email": "bob@example.com", "password": "password123"},
            {"username": "carol", "email": "carol@example.com", "password": "password123"},
        ]
        for u in users:
            if not User.objects.filter(username=u["username"]).exists():
                user = User.objects.create_user(username=u["username"], email=u["email"], password=u["password"])
                self.stdout.write(self.style.SUCCESS(f"Created user: {user.username}"))
            else:
                self.stdout.write(self.style.WARNING(f"User {u['username']} already exists."))
        # Add more test data creation logic here as needed
