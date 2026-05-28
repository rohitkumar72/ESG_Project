from django.urls import path

from ingestion.views import (
    UploadAPIView
)

urlpatterns = [

    path(
        'upload/',
        UploadAPIView.as_view(),name='upload-file'
    ),
]