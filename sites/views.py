# ─────────────────────────────────────────────────────────────────
# sites/views.py
# SiteDashboardView délègue vers sensors.views
# pour éviter les imports circulaires entre les apps.
# ─────────────────────────────────────────────────────────────────

from rest_framework.views       import APIView
from rest_framework.response    import Response
from rest_framework             import status
from rest_framework.permissions import IsAuthenticated

from accounts.permissions import IsAdminRole
from .models      import Site
from .serializers import SiteSerializer


class SiteListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        sites  = Site.objects.select_related('technician').all()
        search = request.query_params.get('search', '')
        if search:
            sites = sites.filter(name__icontains=search)
        return Response({'count': sites.count(),
                         'results': SiteSerializer(sites, many=True).data})

    def post(self, request):
        if request.user.role != 'ADMIN':
            return Response({'error': "Réservé à l'administrateur."},
                            status=status.HTTP_403_FORBIDDEN)
        serializer = SiteSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class SiteDetailView(APIView):
    permission_classes = [IsAdminRole]

    def get_object(self, pk):
        try:
            return Site.objects.select_related('technician').get(pk=pk)
        except Site.DoesNotExist:
            return None

    def get(self, request, pk):
        site = self.get_object(pk)
        if not site:
            return Response({'error': 'Site introuvable.'}, status=status.HTTP_404_NOT_FOUND)
        return Response(SiteSerializer(site).data)

    def put(self, request, pk):
        site = self.get_object(pk)
        if not site:
            return Response({'error': 'Site introuvable.'}, status=status.HTTP_404_NOT_FOUND)
        serializer = SiteSerializer(site, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        return self.put(request, pk)

    def delete(self, request, pk):
        site = self.get_object(pk)
        if not site:
            return Response({'error': 'Site introuvable.'}, status=status.HTTP_404_NOT_FOUND)
        site.delete()
        return Response({'message': 'Site supprimé.'}, status=status.HTTP_204_NO_CONTENT)


class SiteDashboardView(APIView):
    """
    GET /api/sites/<pk>/dashboard/
    Import local pour éviter les imports circulaires entre 'sites' et 'sensors'.
    """
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        from sensors.views import SiteDashboardView as SensorDashView
        return SensorDashView().get(request, pk)