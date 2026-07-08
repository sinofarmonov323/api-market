from django.shortcuts import render
from django.http import Http404

from .models import API


def HomePage(request):
    apis = API.objects.all()
    return render(request, "index.html", context={"apis": apis})


def APIDocsAPIPage(request, hidden_name):
    api = API.objects.filter(hidden_name=hidden_name).first()
    if api is None:
        raise Http404("API not found")

    docs = api.docs.first()
    endpoints = docs.endpoints.all() if docs else []

    return render(
        request,
        "apidocs.html",
        context={
            "docs": docs,
            "api": api,
            "endpoints": endpoints,
        },
    )
