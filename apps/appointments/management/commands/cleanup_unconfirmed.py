from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta

from apps.appointments.models import Appointment


class Command(BaseCommand):
    help = "Удаляет неподтверждённые записи старше 24 часов"

    def handle(self, *args, **kwargs):

        threshold = timezone.now() - timedelta(hours=24)

        expired = Appointment.objects.filter(
            is_confirmed=False,
            created_at__lt=threshold
        )

        count = expired.count()

        for appointment in expired:
            time_slot = appointment.time_slot
            time_slot.is_available = True
            time_slot.save()

            appointment.delete()

        self.stdout.write(
            self.style.SUCCESS(
                f"Удалено неподтверждённых записей: {count}"
            )
        )
