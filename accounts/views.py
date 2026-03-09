from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from .models import User
from .permissions import IsAdminRole
from .serializers import (
    TechnicianCreateSerializer,
    TechnicianListSerializer,
    TechnicianUpdateSerializer,
)


class TechnicianListCreateView(APIView):
    permission_classes = [IsAdminRole]

    def get(self, request):
        technicians = User.objects.filter(role=User.Role.TECHNICIAN).order_by('-date_joined')
        serializer = TechnicianListSerializer(technicians, many=True)
        return Response({'count': technicians.count(), 'results': serializer.data})

    def post(self, request):
        serializer = TechnicianCreateSerializer(data=request.data)
        if serializer.is_valid():
            technician = serializer.save()
            return Response(TechnicianListSerializer(technician).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TechnicianDetailView(APIView):
    permission_classes = [IsAdminRole]

    def get_object(self, pk):
        try:
            return User.objects.get(pk=pk, role=User.Role.TECHNICIAN)
        except User.DoesNotExist:
            return None

    def get(self, request, pk):
        tech = self.get_object(pk)
        if not tech:
            return Response({'error': 'Technicien introuvable.'}, status=status.HTTP_404_NOT_FOUND)
        return Response(TechnicianListSerializer(tech).data)

    def put(self, request, pk):
        tech = self.get_object(pk)
        if not tech:
            return Response({'error': 'Technicien introuvable.'}, status=status.HTTP_404_NOT_FOUND)
        serializer = TechnicianUpdateSerializer(tech, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(TechnicianListSerializer(serializer.instance).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        return self.put(request, pk)

    def delete(self, request, pk):
        tech = self.get_object(pk)
        if not tech:
            return Response({'error': 'Technicien introuvable.'}, status=status.HTTP_404_NOT_FOUND)
        tech.delete()
        return Response({'message': 'Technicien supprimé.'}, status=status.HTTP_204_NO_CONTENT)


class DashboardStatsView(APIView):
    permission_classes = [IsAdminRole]

    def get(self, request):
        total = User.objects.filter(role=User.Role.TECHNICIAN).count()
        active = User.objects.filter(role=User.Role.TECHNICIAN, is_active=True).count()
        return Response({
            'admin': {
                'email': request.user.email,
                'first_name': request.user.first_name,
                'last_name': request.user.last_name,
                'role': request.user.role,
            },
            'stats': {
                'total_technicians': total,
                'active_technicians': active,
                'inactive_technicians': total - active,
            }
        })