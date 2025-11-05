from django.shortcuts import render

# Create your views here.
def index(request):
    # Sample 
    return render(request, 'index.html')