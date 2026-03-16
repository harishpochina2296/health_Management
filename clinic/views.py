from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Patient, Doctor, Appointment, Prescription,LabReport
from .serializers import PatientSerializer, DoctorSerializer, AppointmentSerializer, PrescriptionSerializer,LabReportSerializer
from .permissions import IsDoctor, IsPatient
from .tasks import send_appointment_confirmation


class PatientViewSet(viewsets.ModelViewSet):
    serializer_class = PatientSerializer
    queryset = Patient.objects.all() 

    def get_queryset(self):
        user = self.request.user
        if user.role == 'PATIENT':
            return Patient.objects.filter(user=user)
        return Patient.objects.all()

    permission_classes = [IsAuthenticated]


class DoctorViewSet(viewsets.ModelViewSet):
    serializer_class = DoctorSerializer
    queryset = Doctor.objects.all()  

    def get_queryset(self):
        user = self.request.user
        if user.role == 'DOCTOR':
            return Doctor.objects.filter(user=user)
        return Doctor.objects.all()

    permission_classes = [IsAuthenticated]


class AppointmentViewSet(viewsets.ModelViewSet):
    serializer_class = AppointmentSerializer
    queryset = Appointment.objects.select_related('patient', 'doctor')

    def get_permissions(self):
        if self.action == 'create':
            return [IsPatient()]
        return [IsAuthenticated()]

    def perform_create(self, serializer):
        appointment = serializer.save()
        try:
            send_appointment_confirmation.delay(appointment.patient.name)
        except Exception:
            pass


"""
class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.select_related('patient', 'doctor')
    serializer_class = AppointmentSerializer

    def perform_create(self, serializer):
        appointment = serializer.save()
        # send_appointment_confirmation.delay(appointment.patient.name)
"""

class PrescriptionViewSet(viewsets.ModelViewSet):
    serializer_class = PrescriptionSerializer
    queryset = Prescription.objects.all()  

    def get_queryset(self):
        user = self.request.user
        if user.role == 'DOCTOR':
            return Prescription.objects.filter(appointment__doctor__user=user)
        elif user.role == 'PATIENT':
            return Prescription.objects.filter(appointment__patient__user=user)
        elif user.role == 'ADMIN':
            return Prescription.objects.all()
        return Prescription.objects.none()

    def get_permissions(self):
      if self.action == 'create':
        return [IsDoctor()]
      elif self.action in ['update', 'partial_update', 'destroy']:
        return [IsDoctor()]
      return [IsAuthenticated()]


class LabReportViewSet(viewsets.ModelViewSet):
    serializer_class = LabReportSerializer
    queryset = LabReport.objects.all()  

    def get_queryset(self):
        user = self.request.user
        if user.role == 'PATIENT':
            return LabReport.objects.filter(patient__user=user)
        # Doctors see all lab reports of their patients (optional)
        elif user.role == 'DOCTOR':
            return LabReport.objects.filter(patient__appointments__doctor__user=user).distinct()
        elif user.role == 'ADMIN':
            return LabReport.objects.all()
        return LabReport.objects.none()

    permission_classes = [IsAuthenticated]