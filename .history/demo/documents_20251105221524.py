# This file is used to define the Elasticsearch documents for the Book model

from django_elasticsearch_dsl import Document, fields
from django_elasticsearch_dsl.registries import registry
from .models import Book

@registry.register_document
class BookDocument(Document):
    class Index:
        name = 'books'
        # The settings dictionary below customizes the Elasticsearch index:
        # 'number_of_shards': 1  --> Store data in a single shard (good for small datasets or development).
        # 'number_of_replicas': 0  --> No replica shards, so only one copy of the data is stored (faster indexing and less storage required, but no redundancy).
        settings = {
            'number_of_shards': 1,
            'number_of_replicas': 0
        }
    class Django:
        model = Book
        fields = [
            'title',
            'author',
            'description',
        ]

'''
The Django class defines the model and the fields that will be indexed.
The fields are the model fields that will be indexed.
The fields are the model fields that will be indexed.
'''