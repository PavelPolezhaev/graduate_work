from django.db import models

from users.models import User


class Publication(models.Model):
    "Модель для платных публикаций"

# Основные поля
    title = models.CharField(verbose_name="Заголовок", max_length=200)
    image_preview = models.ImageField(
        verbose_name="Превью",
        upload_to="publications/previews",
        blank=True,
        null=True,
        help_text="Превью изображение для публикации"
    )
    content = models.TextField(verbose_name="Текстовый контент")
    video_url = models.URLField(
        verbose_name="Ссылка на видео",
        blank=True,
        null=True,
        help_text="Ссылка на видео"
    )
    video_file = models.FileField(
        verbose_name="Видео файл",
        upload_to="publications/videos/",
        blank=True,
        null=True,
        help_text="Загрузите видео файл"
    )

# Поля доступа
    is_paid = models.BooleanField(verbose_name="Платный контент", default=False)

# Поля для статистики
    views_count = models.PositiveIntegerField(
        verbose_name="Количество просмотров",
        default=0
    )

# Временные метки
    created_at = models.DateTimeField(
        verbose_name="Дата создания",
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        verbose_name="Дата обновления",
        auto_now=True
    )

# Автор
    author = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        verbose_name="Автор",
        null=True,
        blank=True,
        related_name="publications"
    )

    class Meta:
        verbose_name = "Публикация"
        verbose_name_plural = "Публикации"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.title}"

