from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def fruits(request):
    return render(request,'fruits.html')