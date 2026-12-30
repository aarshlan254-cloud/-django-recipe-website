
from django.urls import path
from . import views
from django.urls import  include
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [

    path('', views.home, name='home'),

    path('register/', views.register, name='register'),

    path('login/', views.login_view, name='login'),

    path('logout/', views.logout_view, name='logout'),

    path('my-recipes/', views.my_receipes, name='my_receipes'),

    path('add-recipe/', views.add_receipe, name='add_receipe'),

    path('edit-recipe/<int:id>/', views.edit_receipe, name='edit_receipe'),

    path('delete-recipe/<int:id>/', views.delete_receipe, name='delete_receipe'),

    path('profile/', views.profile, name='profile'),

]
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )