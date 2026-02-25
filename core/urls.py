from django.urls import path
from .views import home, JobListAPIView, JobCreateAPIView

urlpatterns = [
    path('', home),
    path('jobs/', JobListAPIView.as_view()),
    path('jobs/create/', JobCreateAPIView.as_view()),
]
