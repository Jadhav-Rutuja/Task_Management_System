from mongoengine import Document, StringField, EmailField, DateTimeField, BooleanField
from datetime import datetime


class CustomUser(Document):
    """MongoDB User Model using mongoengine"""
    username = StringField(required=True, unique=True, max_length=150)
    email = EmailField(required=True, unique=True)
    first_name = StringField(max_length=150, default='')
    last_name = StringField(max_length=150, default='')
    password = StringField(required=True)
    is_active = BooleanField(default=True)
    date_joined = DateTimeField(default=datetime.now)
    last_login = DateTimeField()

    def __str__(self):
        return self.username

    class Meta:
        collection = 'users'
