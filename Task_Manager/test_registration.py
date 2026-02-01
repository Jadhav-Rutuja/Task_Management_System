#!/usr/bin/env python
"""Test script to verify user registration and login endpoints"""
import os
import django
import json
import requests

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'TaskManager.settings')
django.setup()

from Users.models import CustomUser

# Clear test users
CustomUser.objects(username__in=['testuser', 'testuser2']).delete()

BASE_URL = "http://localhost:8000/api/users"

# Test Registration
print("Testing User Registration...")
register_data = {
    "username": "testuser",
    "email": "test@example.com",
    "password": "testpass123"
}

try:
    response = requests.post(f"{BASE_URL}/register/", json=register_data)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
except Exception as e:
    print(f"Error: {e}")

# Test Login
print("\nTesting User Login...")
login_data = {
    "username": "testuser",
    "password": "testpass123"
}

try:
    response = requests.post(f"{BASE_URL}/login/", json=login_data)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
except Exception as e:
    print(f"Error: {e}")

# Test invalid login
print("\nTesting Invalid Login...")
invalid_login = {
    "username": "testuser",
    "password": "wrongpassword"
}

try:
    response = requests.post(f"{BASE_URL}/login/", json=invalid_login)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
except Exception as e:
    print(f"Error: {e}")

print("\nDone!")
