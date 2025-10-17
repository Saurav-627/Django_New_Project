from django.urls import path
from .views import landing_page, university_list, about_page, login_page, signup_page, university_detail

app_name = 'landing_page'

urlpatterns = [
    path('', landing_page, name='landing_page'),
    path('universities/', university_list, name='university_list'),
    path('about/', about_page, name='about_page'),
    path('login/', login_page, name='login_page'),
    path('signup/', signup_page, name='signup_page'),
    path('university/', university_detail, name='university_detail'),
]
