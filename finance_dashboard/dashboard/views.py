from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Sum
from django.db.models.functions import TruncMonth, TruncWeek
from transactions.models import Transaction
from users.permissions import IsViewer, IsAnalystOrAdmin


class SummaryView(APIView):
    permission_classes = [IsAuthenticated,IsViewer | IsAnalystOrAdmin]

    def get(self, request):
        income = Transaction.objects.filter(type='INCOME').aggregate(Sum('amount'))['amount__sum'] or 0
        expense = Transaction.objects.filter(type='EXPENSE').aggregate(Sum('amount'))['amount__sum'] or 0

        return Response({
            "total_income": income,
            "total_expense": expense,
            "net_balance": income - expense
        })


class CategorySummaryView(APIView):
    permission_classes = [IsAuthenticated,IsViewer | IsAnalystOrAdmin]

    def get(self, request):
        data = Transaction.objects.values('category').annotate(total=Sum('amount'))
        return Response(data)


class MonthlyTrendView(APIView):
    permission_classes = [IsAuthenticated,IsViewer | IsAnalystOrAdmin]

    def get(self, request):
        data = Transaction.objects.annotate(
            month=TruncMonth('date')
        ).values('month').annotate(total=Sum('amount')).order_by('month')

        return Response(data)


class WeeklyTrendView(APIView):
    permission_classes = [IsAuthenticated,IsViewer | IsAnalystOrAdmin]

    def get(self, request):
        data = Transaction.objects.annotate(
            week=TruncWeek('date')
        ).values('week').annotate(total=Sum('amount')).order_by('week')

        return Response(data)


class RecentActivityView(APIView):
    permission_classes = [IsAuthenticated,IsViewer | IsAnalystOrAdmin]

    def get(self, request):
        data = Transaction.objects.filter(is_deleted=False).order_by('-date')[:5]

        result = [
            {
                "id": t.id,
                "amount": t.amount,
                "type": t.type,
                "category": t.category,
                "date": t.date,
                "note": t.note
            } for t in data
        ]

        return Response(result)

