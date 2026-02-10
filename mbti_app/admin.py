from django.contrib import admin
from .models import TestResult

@admin.register(TestResult)
class TestResultAdmin(admin.ModelAdmin):
    list_display = ('name', 'mbti_type', 'created_at')
    list_filter = ('mbti_type', 'created_at')
    search_fields = ('name', 'mbti_type')
    readonly_fields = ('created_at',)
