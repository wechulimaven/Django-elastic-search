from django.shortcuts import render
from .documents import BookDocument

# Create your views here.
def index(request):
    # Sample search with query parameter 'q'
    search = BookDocument.search()
    search.aggs.bucket('authors', 'terms', field='author.keyword')
    results = search.execute()

    for bucket in results.aggregations.authors.buckets:
        print(f"{bucket.key}: {bucket.doc_count} books")
    q = request.GET.get('q')
    context = {}
    if q:
        # results = BookDocument.search().query("match", title=q).to_queryset() # This searches with the title field and returns a exact match of the title
        
        # Multi-match query searches across title, author, and description fields
        results = BookDocument.search().query(
            "multi_match",
            query=q,
            fields=['title', 'author', 'description'],
            fuzziness='AUTO'  # Handles typos and similar words,,,ie looks for word patterns like "bas" to match "basics"
        ).execute()
        # Fuzziness='AUTO' allows for typos and similar words, It also ranks the results based ont he word typos
        context['results'] = results
    else:
        context['results'] = []

        # You can either use the to_queryset() method or the execute() method to get the results
    return render(request, 'index.html', context)