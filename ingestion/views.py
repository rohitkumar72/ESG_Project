from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView

from rest_framework.response import Response

from rest_framework import status

from ingestion.models import (
    DataSource
)

from ingestion.services import (
    process_csv
)


class UploadAPIView(APIView):

    def post(self, request):

        try:

            uploaded_file = request.FILES.get(
                'file'
            )

            tenant_id = request.data.get(
                'tenant_id'
            )

            source_type = request.data.get(
                'source_type'
            )

            datasource = DataSource.objects.create(
                tenant_id=tenant_id,
                source_type=source_type,
                uploaded_by='admin',
                original_filename=uploaded_file.name
            )

            process_csv(
                uploaded_file,
                datasource
            )

            return Response(
                {
                    'message': (
                        'File uploaded successfully'
                    )
                },
                status=status.HTTP_201_CREATED
            )

        except Exception as e:

            return Response(
                {
                    'error': str(e)
                },
                status=status.HTTP_400_BAD_REQUEST
            )