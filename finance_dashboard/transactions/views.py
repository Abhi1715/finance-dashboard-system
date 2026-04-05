from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Transaction
from .serializers import TransactionSerializer
from users.permissions import IsAdmin, IsAnalystOrAdmin

class TransactionViewSet(viewsets.ModelViewSet):
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer

    def get_queryset(self):
        qs = Transaction.objects.filter(is_deleted=False)

        txn_type = self.request.query_params.get('type')
        category = self.request.query_params.get('category')
        start = self.request.query_params.get('start_date')
        end = self.request.query_params.get('end_date')

        if txn_type:
            qs = qs.filter(type=txn_type)
        if category:
            qs = qs.filter(category=category)
        if start and end:
            qs = qs.filter(date__range=[start, end])

        return qs

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAdmin()]
        return [IsAuthenticated(), IsAnalystOrAdmin()]

    def perform_destroy(self, instance):
        instance.is_deleted = True
        instance.save()

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)