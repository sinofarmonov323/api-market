from django.contrib import admin
from .models import API, Doc, Endpoint, Param

# Register your models here.

admin.site.register(API)
admin.site.register(Doc)
admin.site.register(Endpoint)
admin.site.register(Param)
