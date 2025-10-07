from django.contrib import admin
from django.urls import path
from a import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('create/',views.create,name="create"),
    path('',views.display,name="display"),
    path('delete/<int:id>',views.delete,name="delete"),
    path('update/<int:id>',views.update,name="update"),
    
]
