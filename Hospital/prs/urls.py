from django.urls import path
from . import views

from django.conf.urls.static import static
from django.conf import settings
urlpatterns = [

    path('', views.index, name='index'),
    path('contact/', views.contact, name='contact'),
    path('service/', views.service, name='service'),
    path('booking/', views.booking, name='booking'),
    path('doctors/', views.doctor_list, name='doctors'),  # ✅ matches {% url 'doctors' %}
    path('departments/', views.department_list, name='departments'),
    path('weborders/', views.weborders, name='weborders'),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
