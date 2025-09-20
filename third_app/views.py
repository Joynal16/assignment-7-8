from django.shortcuts import render

def Hello(request):
    return render(request, 'third/e.html')

def Hi(request):
    return render(request, 'third/f.html')
