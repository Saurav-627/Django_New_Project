from django.urls import path
from .views import landing_page, university_list

app_name = 'landing_page'

urlpatterns = [
    path('', landing_page, name='landing_page'),
    path('universities/', university_list, name='university_list'),
]
