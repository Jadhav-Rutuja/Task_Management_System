from mongoengine import Document, StringField, DateTimeField
from datetime import datetime


class Task(Document):
    """MongoDB Task Model using mongoengine"""
    user_id = StringField(required=True) 
    title = StringField(required=True, max_length=100)
    description = StringField(required=True)
    status = StringField(default='Pending', choices=['Pending', 'In Progress', 'Completed'])
    created_at = DateTimeField(default=datetime.now)
    updated_at = DateTimeField(default=datetime.now)

    def __str__(self):
        return self.title

    class Meta:
        collection = 'Tasks'
        indexes = ['user_id']
