from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()
router.register('patients', PatientViewSet, basename= 'patient')
router.register('doctors', DoctorViewSet,basename='doctor')
router.register('appointments', AppointmentViewSet,basename= 'appointment')
router.register('prescriptions', PrescriptionViewSet, basename='prescription')
router.register('lab-reports', LabReportViewSet,basename= 'labreport')

urlpatterns = router.urls