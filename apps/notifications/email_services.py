from django.core.mail import send_mail
from django.conf import settings


def send_appointment_confirmation(appointment):

    if not appointment.patient_email:
        return

    subject = "Подтверждение записи на прием"

    message = (
        f"Здравствуйте, {appointment.patient_name}!\n\n"
        f"Вы записаны на прием.\n\n"
        f"Врач: {appointment.doctor}\n"
        f"Услуга: {appointment.service}\n"
        f"Дата: {appointment.time_slot.date}\n"
        f"Время: {appointment.time_slot.start_time}\n\n"
        f"Если вы не записывались — свяжитесь с клиникой."
    )

    try:
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [appointment.patient_email],
            fail_silently=True
        )
    except Exception:
        pass
