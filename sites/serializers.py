from rest_framework import serializers
from .models import Site
from accounts.models import User


class TechnicianMiniSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'email', 'first_name', 'last_name')


class SiteSerializer(serializers.ModelSerializer):
    technician_detail = TechnicianMiniSerializer(source='technician', read_only=True)

    class Meta:
        model = Site
        fields = (
            'id', 'name', 'location', 'phone', 'address',
            'lat', 'lng', 'status',
            'technician', 'technician_detail',
            'created_at', 'updated_at',
        )
        read_only_fields = ('id', 'created_at', 'updated_at', 'technician_detail')

    def validate_technician(self, value):
        if value and value.role != 'TECHNICIAN':
            raise serializers.ValidationError("Seul un TECHNICIAN peut être assigné.")
        return value