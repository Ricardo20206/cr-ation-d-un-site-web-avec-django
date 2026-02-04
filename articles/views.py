from django.shortcuts import render

from .db_articles import articles



def articles_view(request):
    #return HttpResponse("Liste des articles")
    return render(request, 'articles/list.html', context={'articles': articles})