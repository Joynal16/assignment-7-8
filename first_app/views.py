from django.shortcuts import render
from django.http import HttpResponse


def Classes(request):
    a='likon'
    b='abedin'
    ab= {'f_1':a,'f_2':b}
    
    return render(request, 'first/a.html', {'ab':ab})

def students(request):
    context ={
        'name':'joynal',
        'last_name':'abedin',
        'age':23,
        'loc':'Dhaka',
        'hobbie': ['engineer','doctor','labour','hello'],
        'gender':'M',
    }
    return render(request, 'first/b.html', {'context':context})
