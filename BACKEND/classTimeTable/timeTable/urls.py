from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet, TimetableViewSet, AuthLoginView, ChatMessageViewSet


router = DefaultRouter()
router.register(r'users', UserViewSet)
router.register(r'timetables', TimetableViewSet)
router.register("chat", ChatMessageViewSet, basename="chat")

urlpatterns = [
    path('', include(router.urls)),
    path('auth/login/', AuthLoginView.as_view(), name='auth-login'),
]
