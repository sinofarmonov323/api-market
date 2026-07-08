from django.db import models

# Create your models here.

class API(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(default="defaultdesc")
    hidden_name = models.CharField(default="defaultapi")

    def __str__(self):
        return self.name

class Doc(models.Model):
    api = models.ForeignKey(API, on_delete=models.CASCADE, related_name='docs')
    base_url = models.URLField(default="none")

    def __str__(self):
        return self.base_url

class Endpoint(models.Model):
    class Choices(models.TextChoices):
        GET = 'GET'
        POST = 'POST'
        DELETE = 'DELETE'
        PUT = 'PUT'
    docs = models.ForeignKey(Doc, on_delete=models.CASCADE, related_name='endpoints')
    name = models.CharField(default="endpoint")
    method = models.CharField(choices=Choices.choices, default=Choices.GET)
    path = models.CharField(max_length=200)
    
    def __str__(self):
        return f"{self.docs} - {self.method} - {self.path}"

class Param(models.Model):
    params = models.ForeignKey(Endpoint, on_delete=models.CASCADE, related_name="params")
    class ParamType(models.TextChoices):
        INT = 'INTEGER'
        STR = 'STRING'
        BYTE = 'BYTE'
        FLOAT = 'FLOAT'
        BOOL = 'BOOL'
    param = models.CharField(verbose_name="Parameter", help_text="enter a parameter")
    type = models.CharField(choices=ParamType.choices)
    desc = models.TextField()

    def __str__(self):
        return f"{self.param} - {self.params}"
