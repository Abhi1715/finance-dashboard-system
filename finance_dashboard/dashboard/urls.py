from django.urls import path
from .views import *

urlpatterns = [
    path('summary/', SummaryView.as_view()),
    path('categories/', CategorySummaryView.as_view()),
    path('monthly/', MonthlyTrendView.as_view()),
    path('weekly/', WeeklyTrendView.as_view()),
    path('recent/', RecentActivityView.as_view()),
]