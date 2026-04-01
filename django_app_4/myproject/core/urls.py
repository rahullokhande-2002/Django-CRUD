from django.urls import path
from . import views

urlpatterns = [
    path('',views.Home,name='home'),
      path('users/',views.Users,name='users'),
      path('services/',views.Services,name='services'),
        path('contact/',views.Contact,name='contact'),
        
        
         path('delete/<int:id>/',views.Delete,name='delete'),
         path('edit/<int:id>/',views.Edit,name="edit")
      
]
