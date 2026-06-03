from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('movies/', views.movie_list, name='movie_list'),
    path('upcoming/', views.upcoming, name='upcoming'),
    path('watchlist/', views.watchlist_view, name='watchlist'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('anime/<slug:slug>/', views.movie_detail, name='movie_detail'),
    path('anime/<slug:slug>/comment/', views.post_comment, name='post_comment'),
    path('anime/<slug:slug>/rate/', views.rate_anime, name='rate_anime'),
    path('anime/<slug:slug>/watchlist/', views.toggle_watchlist, name='toggle_watchlist'),
    path('comment/<int:comment_id>/edit/', views.edit_comment, name='edit_comment'),
    path('comment/<int:comment_id>/delete/', views.delete_comment, name='delete_comment'),
]
