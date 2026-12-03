from django.contrib.auth import views as auth_views
from django.urls import include, path, reverse_lazy

from . import views

app_name = 'users'

urlpatterns = [
    path(
        'registration/',
        views.RegistrationView.as_view(),
        name='registration',
    ),
    path(
        'edit_profile/',
        views.EditProfileView.as_view(),
        name='edit_profile',
    ),
    path(
        'password_change/',
        auth_views.PasswordChangeView.as_view(
            success_url=reverse_lazy('users:password_change_done')
        ),
        name='password_change',
    ),
    path('', include('django.contrib.auth.urls')),
]
