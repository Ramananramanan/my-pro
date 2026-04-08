from django.urls import path
from .views import ContactFormView, ContactFormDetailView

urlpatterns = [
    path('contact/', ContactFormView.as_view(), name='contact-form'),
    path('contact/<int:pk>/', ContactFormDetailView.as_view(), name='contact-detail'),
]