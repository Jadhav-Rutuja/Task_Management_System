from rest_framework import serializers


class RegisterSerializer(serializers.Serializer):
    """Serializer for user registration with mongoengine"""
    username = serializers.CharField(max_length=150)
    email = serializers.EmailField()
    password = serializers.CharField(min_length=8)

    def validate_username(self, value):
        if not value or len(value.strip()) == 0:
            raise serializers.ValidationError("Username cannot be empty")
        return value

    def validate_email(self, value):
        if not value or len(value.strip()) == 0:
            raise serializers.ValidationError("Email cannot be empty")
        return value


class LoginSerializer(serializers.Serializer):
    """Serializer for user login"""
    username = serializers.CharField()
    password = serializers.CharField()
