from django.urls import path
from .views import HomePage, APIDocsAPIPage

urlpatterns = [
    path('', HomePage, name="homepage"),
    path('/apis/docs/<slug:hdnm>', APIDocsAPIPage, name='apidocs'),
]
