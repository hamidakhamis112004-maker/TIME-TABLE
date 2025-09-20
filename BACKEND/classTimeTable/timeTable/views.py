from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from .models import User, Timetable, ChatMessage
from rest_framework.parsers import MultiPartParser, FormParser
from .serializers import UserSerializer, TimetableSerializer, ChatMessageSerializer

# ---------------------- USER CRUD ----------------------
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    @action(detail=False, methods=['get'], url_path='check-username/(?P<username>[^/.]+)')
    def check_username(self, request, username=None):
        exists = User.objects.filter(username=username).exists()
        return Response({'exists': exists})

    @action(detail=False, methods=['put'], url_path='change-password')
    def change_password(self, request):
        username = request.data.get('username')
        old_password = request.data.get('oldPassword')
        new_password = request.data.get('newPassword')

        user = get_object_or_404(User, username=username)
        if user.password != old_password:
            return Response({"message": "Incorrect current password"}, status=status.HTTP_400_BAD_REQUEST)

        user.password = new_password
        user.save()
        return Response({"message": "Password changed successfully"})
    
    @action(detail=False, methods=['get'], url_path='students')
    def get_students(self, request):
        students = User.objects.filter(role="student")
        serializer = self.get_serializer(students, many=True)
        return Response(serializer.data)


# ---------------------- TIMETABLE CRUD ----------------------
class TimetableViewSet(viewsets.ModelViewSet):
    queryset = Timetable.objects.all()
    serializer_class = TimetableSerializer

    @action(detail=False, methods=['get'], url_path='user/(?P<username>[^/.]+)')
    def get_by_user(self, request, username=None):
        user = get_object_or_404(User, username=username)
        timetables = Timetable.objects.filter(uploaded_by=user)
        serializer = self.get_serializer(timetables, many=True)
        return Response(serializer.data)


# ---------------------- LOGIN ----------------------
class AuthLoginView(APIView):
    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        try:
            user = User.objects.get(username=username)
            if user.password == password:
                return Response({
                    "success": True,
                    "message": "Login successful",
                    "role": user.role,
                    "userId": user.id,
                    "username": user.username
                })
            else:
                return Response({"success": False, "message": "Wrong password"})
        except User.DoesNotExist:
            return Response({"success": False, "message": "User not found"})


# ---------------------- Chart ----------------------
class ChatMessageViewSet(viewsets.ModelViewSet):
    queryset = ChatMessage.objects.all().order_by("send_at")
    serializer_class = ChatMessageSerializer
