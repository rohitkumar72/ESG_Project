from django.urls import path

from normalization.views import (
    ReviewQueueAPIView,
    ApproveRecordAPIView,
    RejectRecordAPIView,
    ReportAPIView
)

urlpatterns = [

    path(
        'review-queue/',
        ReviewQueueAPIView.as_view(),
        name='review-queue'
    ),

    path(
        'approve/<int:pk>/',
        ApproveRecordAPIView.as_view(),
        name='approve-record'
    ),

    path(
        'reject/<int:pk>/',
        RejectRecordAPIView.as_view(),
        name='reject-record'
    ),

    path(
        'reports/',
        ReportAPIView.as_view(),
        name='reports'
    ),
]