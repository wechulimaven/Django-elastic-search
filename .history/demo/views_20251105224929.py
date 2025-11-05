from django.shortcuts import render
from .documents import BookDocument

# Create your views here.
def index(request):
    # Sample search with query parameter 'q'
    q = request.GET.get('q')
    context = {}
    if q:
        results = BookDocument.search().query("match", title=q).to_queryset() # This searches with the title field and returns a exact match of the title
        
        context['results'] = results
    return render(request, 'index.html', context)