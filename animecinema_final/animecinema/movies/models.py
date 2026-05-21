from django.db import models
from django.contrib.auth.models import User


class Anime(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    genre = models.CharField(max_length=100)
    episodes = models.IntegerField()
    year = models.IntegerField()
    rating = models.DecimalField(max_digits=3, decimal_places=1)
    description = models.TextField()
    # Static image path relative to static/movies/images/
    card_image = models.CharField(max_length=200, help_text="filename in static/movies/images/")
    poster_image = models.CharField(max_length=200, help_text="filename in static/movies/images/")
    gallery_urls = models.TextField(blank=True, help_text="Comma-separated image URLs")
    cast_urls = models.TextField(blank=True, help_text="Comma-separated image URLs")

    def __str__(self):
        return self.title

    def get_gallery_list(self):
        return [u.strip() for u in self.gallery_urls.split(',') if u.strip()]

    def get_cast_list(self):
        return [u.strip() for u in self.cast_urls.split(',') if u.strip()]


class Comment(models.Model):
    anime = models.ForeignKey(Anime, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} on {self.anime.title}"


class Rating(models.Model):
    anime = models.ForeignKey(Anime, on_delete=models.CASCADE, related_name='ratings')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    score = models.IntegerField(choices=[(i, i) for i in range(1, 6)])

    class Meta:
        unique_together = ('anime', 'user')

    def __str__(self):
        return f"{self.user.username} rated {self.anime.title}: {self.score}"


class Watchlist(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='watchlist')
    anime = models.ForeignKey(Anime, on_delete=models.CASCADE)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'anime')

    def __str__(self):
        return f"{self.user.username}: {self.anime.title}"
