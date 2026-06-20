from django.db import models
from django.contrib.auth.models import AbstractUser

PENDING = 0
PAID = 1

MONTH = 0
YEAR = 1

PAYMENT_STATUS_CHOICES = (
    (PENDING, "Ожидает оплаты"),
    (PAID, "Оплачено"),
)

SUBSCRIPTION_TYPE_CHOICES = (
    (MONTH, "Месяц"),
    (YEAR, "Год"),
)


class User(AbstractUser):
    username = None
    email = models.EmailField(unique=True, verbose_name="Email")

    avatar = models.ImageField(
        upload_to="users/avatar",
        verbose_name="Аватар",
        blank=True,
        null=True,
        help_text="Загрузите ваш аватар",
    )

    token = models.CharField(max_length=100, verbose_name="Token", blank="True", null=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"

    def __str__(self):
        return f"Email: {self.email} username:{self.username}"


class Subscription(models.Model):
    """Модель подписки пользователя"""

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name="Пользователь",
        related_name="subscriptions"
    )

    type = models.IntegerField(choices=SUBSCRIPTION_TYPE_CHOICES, verbose_name="Тип подписки")

    status = models.IntegerField(choices=PAYMENT_STATUS_CHOICES, verbose_name="Статус оплаты", default=PENDING)

