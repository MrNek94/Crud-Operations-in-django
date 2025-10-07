
from django.contrib import admin
from .models import Student

# Register your models here.
class sinfo(admin.ModelAdmin):
    list_display=('name','email','address','phone')
admin.site.register(Student,sinfo)
