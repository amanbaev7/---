from django.db import models

class Doctor(models.Model):
    full_name = models.CharField(max_length=100, verbose_name='ФИО врача')
    specialization = models.CharField(max_length=155, verbose_name='Специализация врача')
    experience_years = models.PositiveIntegerField(verbose_name='Стаж работы (лет)')
    bio = models.TextField( blank=True,verbose_name='Биография')
    photo = models.ImageField(upload_to='doctors/',blank=True, null=True, verbose_name='фотография')
    is_active = models.BooleanField(default=True, verbose_name='Активен')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')

    class Meta:
        verbose_name = 'Врач'
        verbose_name_plural = 'Врачи'
        ordering = ["-created_at"]

    def __str__(self):
        return self.full_name
    

    


class Clinic(models.Model):

    name = models.CharField(
        max_length=255,
        verbose_name="Название клиники"
    )

    short_description = models.CharField(
        max_length=500,
        verbose_name="Краткое описание"
    )

    full_description = models.TextField(
        verbose_name="Полное описание"
    )

    address = models.CharField(
        max_length=255,
        verbose_name="Адрес"
    )

    phone = models.CharField(
        max_length=25,
        verbose_name="Телефон"
    )

    email = models.EmailField(
        verbose_name="Email"
    )

    map_embed = models.TextField(
        blank=True,
        verbose_name="Код карты (iframe)"
    )

    logo = models.ImageField(
        upload_to="clinic/logo/",
        blank=True,
        null=True,
        verbose_name="Логотип"
    )

    interior_image = models.ImageField(
        upload_to="clinic/interior/",
        blank=True,
        null=True,
        verbose_name="Фото интерьера"
    )

    instagram = models.URLField(
        blank=True,
        verbose_name="Instagram"
    )

    telegram = models.URLField(
        blank=True,
        verbose_name="Telegram"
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

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Дата обновления"
    )

    class Meta:
        verbose_name = "Клиника"
        verbose_name_plural = "Клиника"

    def save(self, *args, **kwargs):
        # Ограничиваем одну запись
        if not self.pk and Clinic.objects.exists():
            raise ValueError("Можно создать только одну запись клиники.")
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
