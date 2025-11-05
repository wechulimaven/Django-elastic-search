from django.shortcuts import render
from .documents import BookDocument

# Create your views here.
def index(request):
    # Sample search with query parameter 'q'
    q = request.GET.get('q')
    context = {}
    if q:
        # Multi-match query searches across title, author, and description fields
        results = BookDocument.search().query(
            "multi_match",
            query=q,
            fields=['title', 'author', 'description'],
            fuzziness='AUTO'  # Handles typos and similar words
        ).to_queryset()
        context['results'] = results
    return render(request, 'index.html', context)