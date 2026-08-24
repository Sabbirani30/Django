from django.urls import path
from . import views

urlpatterns = [
    

   
    path('bio/', views.Biology), 
    path('math/', views.Math),
    path('phy/', views.Physics),
    path('chem/', views.Chemistry),
    path('bd/', views.Big_Data),
    path('signup/', views.User_Signup),
    path('login/', views.User_Login),
    path('first/', views.FirstView.as_view(), name='first-view'),
    path('first_template/', views.First_templateView.as_view(), name='first-template-view'),
   ]