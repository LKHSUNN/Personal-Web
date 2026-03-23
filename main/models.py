from django.db import models


class Profile(models.Model):
	name = models.CharField(max_length=50)
	major = models.CharField(max_length=50)
	intro = models.TextField()
	avatar = models.ImageField(upload_to='avatars/')
	major_courses = models.TextField(blank=True, default='')
	skills = models.TextField(blank=True, default='')

	def __str__(self):
		return self.name


class Blog(models.Model):
	title = models.CharField(max_length=100)
	content = models.TextField()
	created_time = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ['-created_time']

	def __str__(self):
		return self.title
