from django.shortcuts import render

# Create your views here.

apis = {"apis": [
    {
        'title': "Kino Topuvchi API",
        "desc": "O'zbekga dublaj qilingan xorij va o'zbek kinolarini topib beradi",
        "hidden_name": "moviefinderapi"
    },
    {
        "title": "Instagramdan Video Yuklovchi API",
        "desc": "Instagram Ijtimoiy tarmog'idan video va rasmlar yuklab beradi",
        "hidden_name": "instaapi"
    }
]}

def HomePage(request):
    return render(request, "index.html", context=apis)

def APIDocsAPIPage(request, hdnm):
    requested_api = {}
    for api in apis['apis']:
        if api['hidden_name'] == hdnm:
            requested_api = {'api': {"title": api['title'], "desc": api['desc'], "hiddne_name": api['hidden_name']}}
    print(requested_api)
    return render(request, "apidocs.html", context=requested_api)
