from datetime import datetime, timedelta

from django.utils import timezone
from apps.appointments.models import TimeSlot, WorkSchedule

def generate_slots_for_date(doctor, date):

    weekday = date.weekday()
    try:
        schedule = WorkSchedule.objects.get(
            doctor=doctor,
            weekday=weekday
        )
    except WorkSchedule.DoesNotExist:
        return  

    if TimeSlot.objects.filter(doctor=doctor, date=date).exists():
        return
    
    start_datetime = datetime.combine(date, schedule.start_time)
    end_datetime = datetime.combine(schedule.end_time)

    slot_duration = timedelta(minutes=schedule.slot_duration)
    current_time = start_datetime
    slots_to_create = []

    while current_time + slot_duration <= end_datetime:
        slots_to_create.append(
            TimeSlot(
                doctor=doctor,
                date=date,
                starrt_time=current_time.time(),
                end_time=(current_time + slot_duration).time(),
                is_available=True
            )
        )
        current_time += slot_duration

    TimeSlot.objects.bulk_create(slots_to_create)