from django.shortcuts import render
from django.http import HttpResponse


def Teachers(request):
    return render(request, 'second/c.html')

def peoples(request):
    return render(request, 'second/d.html')
