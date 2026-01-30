from rest_framework import serializers
from django.contrib.auth.hashers import check_password
from .models import User


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ('id', 'email', 'password')

    def create(self, validated_data):
        return User.objects.create_user(
            email=validated_data['email'],
            password=validated_data['password']
        )


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        try:
            user = User.objects.get(email=data['email'])
        except User.DoesNotExist:
            raise serializers.ValidationError("Email yoki parol xato")

        if not user.check_password(data['password']):
            raise serializers.ValidationError("Email yoki parol xato")

        if not user.is_active:
            raise serializers.ValidationError("Account faol emas")

        return user
