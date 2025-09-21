from django.contrib import admin
from .models import Doctor

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'specialization', 'license_number', 'years_of_experience')
    list_filter = ('specialization', 'years_of_experience', 'created_at')
    search_fields = ('name', 'email', 'license_number')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('name',)
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('name', 'email', 'phone')
        }),
        ('Professional Information', {
            'fields': ('specialization', 'license_number', 'years_of_experience')
        }),
        ('Address', {
            'fields': ('address',)
        }),
        ('System Information', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )