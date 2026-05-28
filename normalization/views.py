from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView

from rest_framework.response import Response

from normalization.models import (
    NormalizedRecord
)

from normalization.serializers import (
    NormalizedRecordSerializer
)


class ReviewQueueAPIView(APIView):

    def get(self, request):

        records = (
            NormalizedRecord.objects.filter(
                review_status='PENDING'
            )
        )

        serializer = (
            NormalizedRecordSerializer(
                records,
                many=True
            )
        )

        return Response(serializer.data)
    
class ApproveRecordAPIView(APIView):

    def post(self, request, pk):

        try:

            record = (
                NormalizedRecord.objects.get(
                    id=pk
                )
            )

            record.review_status = (
                'APPROVED'
            )

            record.is_locked = True

            record.save()

            return Response(
                {
                    'message': (
                        'Record approved'
                    )
                }
            )

        except Exception as e:

            return Response(
                {
                    'error': str(e)
                }
            )
        
class RejectRecordAPIView(APIView):

    def post(self, request, pk):

        try:

            record = (
                NormalizedRecord.objects.get(
                    id=pk
                )
            )

            record.review_status = (
                'REJECTED'
            )

            record.save()

            return Response(
                {
                    'message': (
                        'Record rejected'
                    )
                }
            )

        except Exception as e:

            return Response(
                {
                    'error': str(e)
                }
            )
        
from django.db.models import Sum


class ReportAPIView(APIView):

    def get(self, request):

        scope1 = (
            NormalizedRecord.objects.filter(
                scope='SCOPE_1'
            ).aggregate(
                total=Sum('co2e')
            )
        )

        scope2 = (
            NormalizedRecord.objects.filter(
                scope='SCOPE_2'
            ).aggregate(
                total=Sum('co2e')
            )
        )

        scope3 = (
            NormalizedRecord.objects.filter(
                scope='SCOPE_3'
            ).aggregate(
                total=Sum('co2e')
            )
        )

        return Response({

            'scope_1':
                scope1['total'],

            'scope_2':
                scope2['total'],

            'scope_3':
                scope3['total']

        })