from django.shortcuts import render
from django.http import HttpResponse
 
def index(request):
    return render (request, 'job_tracker/index.html')

# Create your views here.
