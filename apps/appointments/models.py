from django.db import models
from apps.clinic.models import Doctor
from apps.services.models import Service

import uuid


# =========================
# ГРАФИК РАБОТЫ ВРАЧА
# =========================
class WorkSchedule(models.Model):

    WEEKDAYS = [
        (0, 'Понедельник'),
        (1, 'Вторник'),
        (2, 'Среда'),
        (3, 'Четверг'),
        (4, 'Пятница'),
        (5, 'Суббота'),
        (6, 'Воскресенье'),
    ]

    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.CASCADE,
        related_name='schedules',
        verbose_name='Врач'
    )

    weekday = models.IntegerField(
        choices=WEEKDAYS,
        verbose_name='День недели'
    )

    start_time = models.TimeField(verbose_name='Время начала')
    end_time = models.TimeField(verbose_name='Время окончания')

    slot_duration = models.PositiveIntegerField(
        default=30,
        verbose_name='Длительность слота (минут)'
    )

    class Meta:
        verbose_name = 'График работы'
        verbose_name_plural = 'Графики работы'
        unique_together = ('doctor', 'weekday')

        indexes = [
            models.Index(fields=['doctor', 'weekday']),
        ]

    def __str__(self):
        return f"{self.doctor} — {self.get_weekday_display()}"


# =========================
# КОНКРЕТНЫЙ СЛОТ
# =========================
class TimeSlot(models.Model):

    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.CASCADE,
        related_name='time_slots',
        verbose_name='Врач'
    )

    date = models.DateField(verbose_name='Дата')

    start_time = models.TimeField(verbose_name='Время начала')
    end_time = models.TimeField(verbose_name='Время окончания')

    is_available = models.BooleanField(
        default=True,
        verbose_name='Доступен'
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )

    class Meta:
        verbose_name = 'Слот времени'
        verbose_name_plural = 'Слоты времени'
        ordering = ['date', 'start_time']

        constraints = [
            models.UniqueConstraint(
                fields=['doctor', 'date', 'start_time'],
                name='unique_doctor_timeslot'
            )
        ]

        indexes = [
            models.Index(fields=['doctor', 'date']),
            models.Index(fields=['is_available']),
            models.Index(fields=['doctor', 'date', 'is_available']),
        ]

    def __str__(self):
        return f"{self.doctor} — {self.date} {self.start_time}"


# =========================
# ЗАПИСЬ НА ПРИЕМ
# =========================
class Appointment(models.Model):

    STATUS_CHOICES = [
        ('new', 'Новая'),
        ('confirmed', 'Подтверждена'),
        ('canceled', 'Отменена'),
        ('completed', 'Завершена'),
    ]

    patient_name = models.CharField(
        max_length=255,
        verbose_name='Имя пациента'
    )

    patient_phone = models.CharField(
        max_length=25,
        verbose_name='Телефон пациента'
    )

    patient_email = models.EmailField(
        blank=True,
        null=True,
        db_index=True,
        verbose_name='Email пациента'
    )

    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.PROTECT,
        related_name='appointments',
        verbose_name='Врач'
    )

    service = models.ForeignKey(
        Service,
        on_delete=models.PROTECT,
        related_name='appointments',
        verbose_name='Услуга'
    )

    time_slot = models.OneToOneField(
        TimeSlot,
        on_delete=models.PROTECT,
        related_name='appointment',
        verbose_name='Временной слот'
    )

    is_anxious = models.BooleanField(
    default=False,
    verbose_name="Пациент боится стоматологов"
   )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='new',
        verbose_name='Статус'
    )

    comments = models.TextField(
        blank=True,
        verbose_name='Комментарии'
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )

    class Meta:
        verbose_name = 'Запись на прием'
        verbose_name_plural = 'Записи на прием'
        ordering = ['-created_at']

        indexes = [
            models.Index(fields=['status']),
            models.Index(fields=['doctor', 'created_at']),
            models.Index(fields=['time_slot']),
        ]


    confirmation_token = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True,
        verbose_name="Токен подтверждения"
    )


    is_confirmed = models.BooleanField(
        default=False,
        verbose_name="Подтверждена пациентом"
        )


    def __str__(self):
        return f"{self.patient_name} — {self.doctor}"


class QuickRequest(models.Model):

    patient_name = models.CharField(
        max_length=255,
        verbose_name="Имя"
    )

    phone = models.CharField(
        max_length=25,
        verbose_name="Телефон"
    )

    message = models.TextField(
        blank=True,
        verbose_name="Сообщение"
    )

    is_processed = models.BooleanField(
        default=False,
        verbose_name="Обработано"
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата создания"
    )

    class Meta:
        verbose_name = "Быстрая заявка"
        verbose_name_plural = "Быстрые заявки"
        ordering = ["-created_at"]

        indexes = [
            models.Index(fields=["is_processed"]),
            models.Index(fields=["created_at"]),
        ]

    def __str__(self):
        return f"{self.patient_name} — {self.phone}"
