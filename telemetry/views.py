from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .serializers import TelemetryIngestSerializer


@api_view(["POST"])
def ingest_telemetry(request):
    serializer = TelemetryIngestSerializer(data=request.data)
    if serializer.is_valid():
        t = serializer.save()
        return Response({"ok": True, "id": t.id}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

from django.shortcuts import render
from .models import Telemetry
from core.models import Device


def dashboard(request):
    devices_count = Device.objects.count()
    telemetry_count = Telemetry.objects.count()
    latest_data = Telemetry.objects.all()[:5]

    return render(request, "telemetry/dashboard.html", {
        "devices_count": devices_count,
        "telemetry_count": telemetry_count,
        "latest_data": latest_data,
    })