from django.shortcuts import render
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets,status , filters
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Request_Item, Attachment
from .serializers import RequestItemSerializer , AttachmentSerializer

# Create your views here.
class RequestItemViewSet(viewsets.ModelViewSet):
    queryset = Request_Item.objects.all().order_by("-created_at")
    serializer_class = RequestItemSerializer
    permission_classes = []  #Will need to add auth

    filter_backends = [DjangoFilterBackend , filters.SearchFilter , filters.OrderingFilter]

    filterset_fields = [
        "request_kind",
        "client_name",
        "client_number",
        "issue_category",
    ]
    search_fields = [
        "client_name",
        "client_number",
        "dt_name",
        "model_name"
    ]

    ordering_fields = ["created_at"]

class AttachmentViewSet(viewsets.ModelViewSet):
    queryset = Attachment.objects.all().order_by("-uploaded_at")
    serializer_class = AttachmentSerializer
