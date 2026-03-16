from celery import shared_task

@shared_task
def send_appointment_confirmation(patient_name):
    message = f"Appointment confirmed for {patient_name}"
    print(message)
    return message