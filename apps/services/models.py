from django.db import models
from django.utils.text import slugify

class Service(models.Model):
    title = models.CharField(max_length=155, verbose_name='Название услуги')
    slug = models.SlugField(unique=True, verbose_name = 'URL-идентификатор')
    short_description = models.CharField(max_length=255, verbose_name = 'Краткое описание')
    full_descriptions = models.TextField(verbose_name = 'Полное описание')
    price_from = models.DecimalField(max_digits=10, decimal_places=2, verbose_name = 'Цена от ')
    is_active = models.BooleanField(default=True, verbose_name = 'Активен')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name = 'Дата создания')

    class Meta:
        verbose_name = 'Услуга'
        verbose_name_plural = 'Услуги'
        ordering = ["title"]
        indexes =[
            models.Index(fields=['slug']),
            models.Index(fields=['is_active']),
        ]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title