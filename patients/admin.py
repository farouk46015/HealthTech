from django.contrib import admin
from .models import Patient

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'dob', 'sex', 'ethnic_background')
    list_filter = ('sex', 'ethnic_background')
    search_fields = ('first_name', 'last_name')
    readonly_fields = ('id',)
    fieldsets = (
        ('Personal Information', {
            'fields': ('first_name', 'last_name', 'dob', 'sex', 'ethnic_background')
        }),
        ('Measurements', {
            'fields': ('weight', 'height'),
        }),
    )
