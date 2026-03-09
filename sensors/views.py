# ─────────────────────────────────────────────────────────────────
# sensors/views.py
#
# Endpoints :
#   GET  /api/sites/<pk>/dashboard/  → dashboard complet
#   GET  /api/sensors/?site=<id>     → historique des relevés
#   POST /api/sensors/               → créer un relevé (IoT)
# ─────────────────────────────────────────────────────────────────

from rest_framework.views       import APIView
from rest_framework.response    import Response
from rest_framework             import status
from rest_framework.permissions import IsAuthenticated

from sites.models      import Site
from sites.serializers import SiteSerializer
from .models           import SensorData
from .serializers      import SensorDataSerializer, SensorDataCreateSerializer


class SiteDashboardView(APIView):
    """
    GET /api/sites/<pk>/dashboard/

    Retourne :
      {
        "site"    : { ...infos site... },
        "instant" : { ...dernière mesure capteur... },
        "history" : [ { time, air_temperature, ... }, ... ]
      }

    SQL instant  → SELECT * FROM sensor_data WHERE site_id=<pk>
                   ORDER BY created_at DESC LIMIT 1;

    SQL history  → SELECT * FROM sensor_data WHERE site_id=<pk>
                   ORDER BY created_at ASC LIMIT 50;
    """
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):

        # 1. Vérifier que le site existe
        try:
            site = Site.objects.select_related('technician').get(pk=pk)
        except Site.DoesNotExist:
            return Response({'error': f'Site #{pk} introuvable.'},
                            status=status.HTTP_404_NOT_FOUND)

        # 2. Dernière mesure (ORDER BY created_at DESC LIMIT 1)
        #    .first() fonctionne grâce à Meta.ordering = ['-created_at']
        latest = SensorData.objects.filter(site=site).first()

        if latest:
            # ✅ Données réelles depuis PostgreSQL
            instant = {
                'irrigation_flow' : latest.irrigation_flow,
                'solar_voltage'   : latest.solar_voltage,
                'solar_power'     : latest.solar_power,
                'valve_status'    : latest.valve_status,
                'air_temperature' : latest.air_temperature,
                'air_humidity'    : latest.air_humidity,
                'soil_temperature': latest.soil_temperature,
                'soil_humidity'   : latest.soil_humidity,
                'last_update'     : latest.created_at.strftime('%d/%m/%Y %H:%M:%S'),
                'has_data'        : True,
            }
        else:
            # ⚠️ Aucune ligne dans sensor_data → valeurs neutres
            # Insérer des données via pgAdmin pour les voir apparaître ici
            instant = {
                'irrigation_flow' : 0, 'solar_voltage': 0, 'solar_power': 0,
                'valve_status'    : 'closed',
                'air_temperature' : 0, 'air_humidity': 0,
                'soil_temperature': 0, 'soil_humidity': 0,
                'last_update'     : None,
                'has_data'        : False,   # flag → frontend affiche la bannière SQL
            }

        # 3. Historique pour les graphiques (ORDER BY created_at ASC)
        records = (
            SensorData.objects
            .filter(site=site)
            .order_by('created_at')   # chronologique pour les courbes
            [:50]
        )

        history = [
            {
                'time'            : r.created_at.strftime('%d/%m %H:%M'),
                'air_temperature' : r.air_temperature,
                'air_humidity'    : r.air_humidity,
                'soil_temperature': r.soil_temperature,
                'soil_humidity'   : r.soil_humidity,
                'irrigation_flow' : r.irrigation_flow,
                'solar_power'     : r.solar_power,
            }
            for r in records
        ]

        return Response({
            'site'   : SiteSerializer(site).data,
            'instant': instant,
            'history': history,
        })


class SensorDataListCreateView(APIView):
    """
    GET  /api/sensors/?site=<id>  → 50 derniers relevés d'un site
    POST /api/sensors/            → enregistrer un relevé (capteur IoT)
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        site_id = request.query_params.get('site')
        if not site_id:
            return Response({'error': 'Paramètre requis : ?site=<id>'},
                            status=status.HTTP_400_BAD_REQUEST)
        qs = SensorData.objects.filter(site_id=site_id).order_by('-created_at')[:50]
        return Response({'count': qs.count(),
                         'results': SensorDataSerializer(qs, many=True).data})

    def post(self, request):
        serializer = SensorDataCreateSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)