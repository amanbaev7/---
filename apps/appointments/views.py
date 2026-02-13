from datetime import timedelta
from django.db import transaction
from django.utils import timezone
from django.utils.dateparse import parse_date

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny

from apps.clinic.models import Doctor
from .models import Appointment, TimeSlot, QuickRequest
from .serializers import AppointmentCreateSerializer, TimeSlotSerializer, QuickRequestSerializer
from .services import generate_slots_for_date


class AppointmentViewSet(viewsets.GenericViewSet):

    permission_classes = [AllowAny]
    serializer_class = AppointmentCreateSerializer
    queryset = Appointment.objects.all()

    # =========================
    # СОЗДАНИЕ ЗАПИСИ
    # =========================
    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(
            {"detail": "Запись успешно создана."},
            status=status.HTTP_201_CREATED
        )

    # =========================
    # ПОЛУЧЕНИЕ СВОБОДНЫХ СЛОТОВ
    # =========================
    @action(detail=False, methods=["get"], url_path="available-slots")
    def available_slots(self, request):

        doctor_id = request.query_params.get("doctor_id")
        date_str = request.query_params.get("date")

        if not doctor_id or not date_str:
            return Response(
                {"detail": "Параметры doctor_id и date обязательны."},
                status=status.HTTP_400_BAD_REQUEST
            )

        date = parse_date(date_str)

        if not date:
            return Response(
                {"detail": "Формат даты: YYYY-MM-DD."},
                status=status.HTTP_400_BAD_REQUEST
            )

        today = timezone.now().date()

        if date < today:
            return Response([], status=status.HTTP_200_OK)

        if date > today + timedelta(days=30):
            return Response(
                {"detail": "Доступно максимум на 30 дней вперёд."},
                status=status.HTTP_400_BAD_REQUEST
            )

        doctor = Doctor.objects.filter(pk=doctor_id).first()
        if not doctor:
            return Response(
                {"detail": "Врач не найден."},
                status=status.HTTP_404_NOT_FOUND
            )

        # Генерация слотов при необходимости
        generate_slots_for_date(doctor, date)

        slots = TimeSlot.objects.filter(
            doctor=doctor,
            date=date,
            is_available=True
        ).order_by("start_time")

        serializer = TimeSlotSerializer(slots, many=True)
        return Response(serializer.data)

    # =========================
    # ОТМЕНА ЗАПИСИ
    # =========================
    @action(detail=True, methods=["post"], url_path="cancel")
    @transaction.atomic
    def cancel(self, request, pk=None):

        appointment = self.get_object()

        if appointment.status == "canceled":
            return Response(
                {"detail": "Запись уже отменена."},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Разблокируем слот
        time_slot = appointment.time_slot
        time_slot.is_available = True
        time_slot.save()

        appointment.status = "canceled"
        appointment.save()

        return Response(
            {"detail": "Запись успешно отменена."},
            status=status.HTTP_200_OK
        )

    # =========================
    # СТАТИСТИКА
    # =========================
    @action(detail=False, methods=["get"], url_path="stats")
    def stats(self, request):

        today = timezone.now().date()

        today_count = Appointment.objects.filter(
            time_slot__date=today
        ).count()

        month_count = Appointment.objects.filter(
            time_slot__date__month=today.month,
            time_slot__date__year=today.year
        ).count()

        return Response({
            "today_appointments": today_count,
            "month_appointments": month_count,
        })


class QuickRequestViewSet(viewsets.GenericViewSet):

    permission_classes = [AllowAny]
    serializer_class = QuickRequestSerializer
    queryset = QuickRequest.objects.all()

    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        instance = serializer.save()

        # Telegram уведомление
        message = (
            f"<b>Новая быстрая заявка</b>\n\n"
            f"Имя: {instance.patient_name}\n"
            f"Телефон: {instance.phone}\n"
            f"Сообщение: {instance.message}"
        )

        send_telegram_message(message)

        return Response(
            {"detail": "Заявка успешно отправлена."},
            status=status.HTTP_201_CREATED
        )