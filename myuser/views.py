from django.shortcuts import render
from django.http import HttpResponse

def func(request):
    firstname = "Nankpak"
    lastname = "Tanfa Tanko"
    school_list = ['plasu','uni jos'] 
    return render(request, "index.html",{'firstname':firstname, "lastname":lastname, "school_list":school_list})

def counter(request):
    text = request.POST['text']
    amount_word = len(text.split())
    return render(request, 'index.html', {"amount_word":amount_word})

# Create your views here.
