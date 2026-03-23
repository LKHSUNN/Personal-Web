from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import LoginForm, RegisterForm
from .models import Blog, Profile


def _parse_list_text(raw_text):
	if not raw_text:
		return []
	items = []
	for line in raw_text.replace('，', ',').splitlines():
		for part in line.split(','):
			value = part.strip()
			if value:
				items.append(value)
	return items


def index_view(request):
	if request.user.is_authenticated:
		return redirect('home')
	return redirect('login')


def login_view(request):
	if request.user.is_authenticated:
		return redirect('home')

	form = LoginForm(request, data=request.POST or None)
	if request.method == 'POST' and form.is_valid():
		login(request, form.get_user())
		return redirect('home')

	return render(request, 'login.html', {'form': form})


def register_view(request):
	if request.user.is_authenticated:
		return redirect('home')

	form = RegisterForm(request.POST or None)
	if request.method == 'POST' and form.is_valid():
		user = form.save()
		login(request, user)
		return redirect('home')

	return render(request, 'register.html', {'form': form})


@login_required
def home_view(request):
	profile = Profile.objects.first()
	context = {
		'profile': profile,
		'major_courses': _parse_list_text(profile.major_courses) if profile else [],
		'skills': _parse_list_text(profile.skills) if profile else [],
	}
	return render(request, 'home.html', context)


@login_required
def blog_list_view(request):
	blogs = Blog.objects.all()
	return render(request, 'blog_list.html', {'blogs': blogs})


@login_required
def blog_detail_view(request, blog_id):
	blog = get_object_or_404(Blog, id=blog_id)
	return render(request, 'blog_detail.html', {'blog': blog})


@login_required
def logout_view(request):
	logout(request)
	return redirect('login')
