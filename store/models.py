import uuid

from django.conf import settings
from django.db import models


def generate_order_number():
    return f"AMZ-{uuid.uuid4().hex[:6].upper()}"


class Order(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="orders",
    )
    name = models.CharField(max_length=120)
    number = models.CharField(
        max_length=10,
        unique=True,
        default=generate_order_number,
    )
    price = models.CharField(max_length=40)
    image = models.CharField(max_length=120)
    status = models.CharField(max_length=40, default="Order received")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.number} - {self.name}"


class SavedItem(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="saved_items",
    )
    name = models.CharField(max_length=120)
    description = models.CharField(max_length=240)
    price = models.CharField(max_length=40)
    image = models.CharField(max_length=120)

    class Meta:
        ordering = ["name"]
        constraints = [
            models.UniqueConstraint(
                fields=["user", "name"],
                name="unique_saved_item_per_user",
            )
        ]

    def __str__(self):
        return self.name
