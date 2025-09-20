from rest_framework import serializers
from .models import User, Timetable, ChatMessage

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'password', 'role']


class TimetableSerializer(serializers.ModelSerializer):
    uploaded_by_username = serializers.CharField(source="uploaded_by.username", read_only=True)

    class Meta:
        model = Timetable
        fields = ['id', 'name', 'file_path', 'uploaded_by', 'uploaded_by_username', 'uploaded_at']


class ChatMessageSerializer(serializers.ModelSerializer):
    send_by_username = serializers.CharField(source="send_by.username", read_only=True)

    class Meta:
        model = ChatMessage
        fields = ["id", "statement", "send_by", "send_by_username", "send_at"]