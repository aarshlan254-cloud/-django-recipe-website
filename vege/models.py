from django.db import models

# Create your models here.

from django.db import models
from django.contrib.auth.models import User


class Receipe(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='receipes'
    )

    receipe_name = models.CharField(max_length=50)

    receipe_description = models.TextField()

    receipe_image = models.ImageField(
        upload_to='Receipe'
    )

    receipe_view_count = models.IntegerField(default=1)

    def __str__(self):
        return self.receipe_name


class Profile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    image = models.ImageField(
        upload_to='profile_pics',
        default='default/default.jpg'
    )

    def __str__(self):
        return self.user.username

