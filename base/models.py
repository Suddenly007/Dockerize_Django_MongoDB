from django.db import models

from mongoengine import Document, fields
import datetime


class User(Document):
    name = fields.StringField(max_length=100, required=True)
    age = fields.IntField(min_value=0)
