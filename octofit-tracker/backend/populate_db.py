"""
Script to populate the OctoFit Tracker database with initial data.
Run this script using: python manage.py shell < populate_db.py
"""

from octofit_tracker.models import *
from django.contrib.auth import get_user_model

User = get_user_model()

def create_users():
    users = [
        {"username": "alice", "email": "alice@example.com", "password": "password123"},
        {"username": "bob", "email": "bob@example.com", "password": "password123"},
        {"username": "carol", "email": "carol@example.com", "password": "password123"},
    ]
    for u in users:
        if not User.objects.filter(username=u["username"]).exists():
            user = User.objects.create_user(username=u["username"], email=u["email"], password=u["password"])
            print(f"Created user: {user.username}")
        else:
            print(f"User {u['username']} already exists.")

def main():
    create_users()
    # Add more population logic here (teams, activities, etc.)

if __name__ == "__main__":
    main()
