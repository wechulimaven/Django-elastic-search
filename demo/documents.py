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
To add this document to the Elasticsearch index, run the following command:
python manage.py search_index --rebuild
This will rebuild the index and add the documents to the index.

To search the index via shell, run the following command:
python manage.py shell
>>> from demo.documents import BookDocument
>>> BookDocument.search().query("match", title="basics")
This returns an elasticsearch query object ie <django_elasticsearch_dsl.search.Search object at 0x10b636610>
To convert this to a Django queryset, run the following command:
>>> results = BookDocument.search().query("match", title="basics").to_queryset()
>>> results.count()
1
>>> results[0].title
'Elasticsearch Basics'

'''