from django.urls import path
from . import views

urlpatterns = [
    path('data/',views.data_details),
    path('data/<int:id>',views.data_list),
    

]
