from django.contrib import admin
from .models import Category,Tag,Prompt
# Register your models here.

admin.site.register(Prompt)
admin.site.register(Category)
admin.site.register(Tag)
