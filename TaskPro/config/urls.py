from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView, TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('accounts.urls')),
    path('api/', include('tasks.urls')),
    path('register/', TemplateView.as_view(template_name='register.html')),
    path('login/', TemplateView.as_view(template_name='login.html')),
    path('dashboard/', TemplateView.as_view(template_name='dashboard.html')),
    path('', RedirectView.as_view(url='/login/')),
]