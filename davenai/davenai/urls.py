from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('chatbot.urls')),
    path('', TemplateView.as_view(template_name='accueil.html'), name='home'),
    path('chat/', TemplateView.as_view(template_name='chat.html'), name='chat'),
    path('blog/', TemplateView.as_view(template_name='blog.html'), name='blog'),
    path('documentation/', TemplateView.as_view(template_name='documentation.html'), name='documentation'),
    path('privacy/', TemplateView.as_view(template_name='privacy.html'), name='privacy'),
    path('terms/', TemplateView.as_view(template_name='terms.html'), name='terms'),
    path('cookies/', TemplateView.as_view(template_name='cookies.html'), name='cookies'),
    path('gdpr/', TemplateView.as_view(template_name='gdpr.html'), name='gdpr'),
    path('faq/', TemplateView.as_view(template_name='faq.html'), name='faq'),
    path('webinaires/', TemplateView.as_view(template_name='webinaires.html'), name='webinars'),
    path('help-center/', TemplateView.as_view(template_name='help_center.html'), name='help-center'),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)