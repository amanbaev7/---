from django.db import models
from apps.services.models import Service
from apps.clinic.models import Doctor


class Case(models.Model):

    title = models.CharField(
        max_length=255,
        verbose_name="Название кейса"
    )

    slug = models.SlugField(
        unique=True,
        verbose_name="URL"
    )

    service = models.ForeignKey(
        Service,
        on_delete=models.SET_NULL,
        null=True,
        related_name="cases",
        verbose_name="Услуга"
    )

    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.SET_NULL,
        null=True,
        related_name="cases",
        verbose_name="Врач"
    )

    before_image = models.ImageField(
        upload_to="cases/before/",
        verbose_name="Фото ДО"
    )

    after_image = models.ImageField(
        upload_to="cases/after/",
        verbose_name="Фото ПОСЛЕ"
    )

    description = models.TextField(
        verbose_name="Описание лечения"
    )

    is_published = models.BooleanField(
        default=True,
        verbose_name="Опубликован"
    )

    meta_title = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="SEO заголовок"
    )

    meta_description = models.TextField(
        blank=True,
        verbose_name="SEO описание"
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата создания"
    )

    class Meta:
        verbose_name = "Кейс"
        verbose_name_plural = "Кейсы"
        ordering = ["-created_at"]

        indexes = [
            models.Index(fields=["is_published"]),
            models.Index(fields=["slug"]),
        ]

    def __str__(self):
        return self.title



class Review(models.Model):

    RATING_CHOICES = [
        (1, "1 - Очень плохо"),
        (2, "2 - Плохо"),
        (3, "3 - Нормально"),
        (4, "4 - Хорошо"),
        (5, "5 - Отлично"),
    ]

    patient_name = models.CharField(
        max_length=255,
        verbose_name="Имя пациента"
    )

    text = models.TextField(
        verbose_name="Текст отзыва"
    )

    rating = models.IntegerField(
        choices=RATING_CHOICES,
        verbose_name="Оценка"
    )

    photo = models.ImageField(
        upload_to="reviews/",
        blank=True,
        null=True,
        verbose_name="Фото пациента"
    )

    is_published = models.BooleanField(
        default=False,
        verbose_name="Опубликован"
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата создания"
    )

    class Meta:
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"
        ordering = ["-created_at"]

        indexes = [
            models.Index(fields=["is_published"]),
            models.Index(fields=["rating"]),
        ]

    def __str__(self):
        return f"{self.patient_name} — {self.rating}"

class VirtualTour(models.Model):

    title = models.CharField(
        max_length=255,
        verbose_name="Название тура"
    )

    embed_url = models.TextField(
        verbose_name="Код или ссылка 360° тура"
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name="Активен"
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата создания"
    )

    class Meta:
        verbose_name = "360° тур"
        verbose_name_plural = "360° туры"

    def __str__(self):
        return self.title
