from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User,Doctor,Patient,Appointment

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    pass


# Doctor Admin
@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'specialization')
    search_fields = ('name', 'specialization')
    list_filter = ('specialization',)


# Patient Admin
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'age', 'phone', 'created_at')
    search_fields = ('name', 'phone')
    list_filter = ('age',)

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'patient', 'doctor', 'date', 'time')
    search_fields = ('patient__name', 'doctor__name')
    list_filter = ('date', 'doctor')