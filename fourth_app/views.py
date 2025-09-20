from django.shortcuts import render

# Create your views here.
def Boy(request):
    return render(request, 'fourth/g.html')

def Girl(request):
    return render(request, 'fourth/h.html')