from rest_framework import serializers
from rest_framework.exceptions import PermissionDenied
from .models import User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'email', 'first_name', 'last_name', 'role', 'is_active', 'date_joined')
        read_only_fields = ('id', 'role', 'is_active', 'date_joined')


class BlockedUserCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('email',)

    def create(self, validated_data):
        raise PermissionDenied("L'inscription publique est désactivée.")


class TechnicianCreateSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ('id', 'email', 'password', 'first_name', 'last_name', 'role')
        read_only_fields = ('id',)

    def validate_role(self, value):
        if value != User.Role.TECHNICIAN:
            raise serializers.ValidationError("Ce endpoint ne crée que des TECHNICIAN.")
        return value

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Email déjà utilisé.")
        return value

    def create(self, validated_data):
        password = validated_data.pop('password')
        validated_data['role'] = User.Role.TECHNICIAN
        user = User(**validated_data)
        user.set_password(password)
        user.is_active = True
        user.save()
        return user


class TechnicianUpdateSerializer(serializers.ModelSerializer):
    """Serializer pour modifier un technicien (sans changer le mot de passe)."""
    password = serializers.CharField(write_only=True, min_length=8, required=False)

    class Meta:
        model = User
        fields = ('id', 'email', 'first_name', 'last_name', 'is_active', 'password')
        read_only_fields = ('id',)

    def validate_email(self, value):
        # Permettre le même email si c'est le même user
        if User.objects.filter(email=value).exclude(pk=self.instance.pk).exists():
            raise serializers.ValidationError("Email déjà utilisé.")
        return value

    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        if password:
            instance.set_password(password)
        instance.save()
        return instance


class TechnicianListSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'email', 'first_name', 'last_name', 'role', 'is_active', 'date_joined')