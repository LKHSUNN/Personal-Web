from django.contrib import admin
from .models import Blog, Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
	list_display = ('id', 'name', 'major', 'major_courses', 'skills')
	search_fields = ('name', 'major')


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
	list_display = ('id', 'title', 'created_time')
	search_fields = ('title',)
	ordering = ('-created_time',)
