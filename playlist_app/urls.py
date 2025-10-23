from django.urls import path , include
from .views import tmdb_search, MovieEntryView, SongEntryView
from rest_framework.routers import DefaultRouter


router = DefaultRouter()
router.register(r'mymovielist', MovieEntryView , basename='my_Movie_list')
router.register(r'mysonglist', SongEntryView , basename='my_song_list')
urlpatterns = [
    path('search/',tmdb_search, name='tmdb_search'),
    #path('topten/',MovieEntryView.as_view(), name='top-ten-list'),
    path('',include(router.urls))
    
]
