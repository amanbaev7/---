from django.utils import timezone
from django.db import transaction
from datetime import timedelta
from rest_framework import serializers

from apps.notifications.services import send_telegram_message
from apps.notifications.email_services import send_appointment_confirmation

from .models import TimeSlot, Appointment, WorkSchedule, QuickRequest


class AppointmentCreateSerializer(serializers.ModelSerializer):

    def validate_patient_email(self, value):
        if value:
            return value.strip().lower()
        return value

    def validate(self, attrs):
        time_slot = attrs.get("time_slot")
        doctor = attrs.get("doctor")

        if not time_slot:
            raise serializers.ValidationError("Слот обязателен.")

        today = timezone.now().date()

        if time_slot.date < today:
            raise serializers.ValidationError(
                "Нельзя записаться на прошедшую дату."
            )

        if time_slot.date > today + timedelta(days=30):
            raise serializers.ValidationError(
                "Запись доступна максимум на 30 дней вперёд."
            )

        if time_slot.doctor != doctor:
            raise serializers.ValidationError(
                "Слот не принадлежит выбранному врачу."
            )

        if not WorkSchedule.objects.filter(
            doctor=doctor,
            weekday=time_slot.date.weekday()
        ).exists():
            raise serializers.ValidationError(
                "Врач не работает в этот день."
            )

        if not time_slot.is_available:
            raise serializers.ValidationError(
                "Слот уже занят."
            )

        return attrs

    @transaction.atomic
    def create(self, validated_data):

        time_slot = validated_data["time_slot"]

        locked_slot = (
            TimeSlot.objects
            .select_for_update()
            .get(pk=time_slot.pk)
        )

        if not locked_slot.is_available:
            raise serializers.ValidationError(
                "Слот уже забронирован."
            )

        locked_slot.is_available = False
        locked_slot.save()

        appointment = Appointment.objects.create(**validated_data)

        anxiety_text = '⚠️ Да' if appointment.is_anxious else "Нет"

        message = (
                   f"<b>Новая запись</b>\n\n"
                   f"Пациент: {appointment.patient_name}\n"
                   f"Телефон: {appointment.patient_phone}\n"
                   f"Врач: {appointment.doctor}\n"
                   f"Дата: {appointment.time_slot.date}\n"
                   f"Время: {appointment.time_slot.start_time}\n"
                   f"Боится стоматолога: {anxiety_text}"
                  )

        send_telegram_message(message)#telegram уведомление администратору
    
        send_appointment_confirmation(appointment)# Email уведомление пациенту

        return appointment
    
        

    class Meta:
        model = Appointment
        fields = [
            "patient_name",
            "patient_phone",   
            "patient_email",
            "doctor",
            "service",
            "is_anxious",
            "time_slot",
            "comments",        
        ]

class TimeSlotSerializer(serializers.ModelSerializer):

    class Meta:
        model = TimeSlot
        fields = ["id", "date", "start_time", "end_time"]

class QuickRequestSerializer(serializers.ModelSerializer):

    class Meta:
        model = QuickRequest
        fields = [
            "patient_name",
            "phone",
            "message",
        ]
