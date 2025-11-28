from django.contrib import admin
from .models import Genre, Movie


admin.site.register(Genre)
admin.site.register(Movie)


# @admin.register(Genre)
# class GenreAdmin(admin.ModelAdmin):
#     list_display = ['title']
#     search_fields = ['title']

# @admin.register(Movie)
# class MovieAdmin(admin.ModelAdmin):
#     list_display = ['title', 'get_genres']
#     search_fields = ['title']
#     filter_horizontal = ['genres']

#     def get_genres(self, obj):
#         return ", ".join([genre.title for genre in obj.genres.all()])
#     get_genres.short_description = 'Genres'
