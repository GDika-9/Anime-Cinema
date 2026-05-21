from django.contrib import admin
from .models import Anime, Comment, Rating, Watchlist

@admin.register(Anime)
class AnimeAdmin(admin.ModelAdmin):
    list_display = ('title', 'genre', 'episodes', 'year', 'rating')
    prepopulated_fields = {'slug': ('title',)}

admin.site.register(Comment)
admin.site.register(Rating)
admin.site.register(Watchlist)
