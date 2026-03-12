from django.db import models
from django.utils import timezone
from datetime import datetime


class TrainingType(models.Model):

    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.name


class Module(models.Model):

    name = models.CharField(max_length=100)

    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.name


class Participant(models.Model):

    participant_name = models.CharField(max_length=200)

    company = models.CharField(max_length=200, blank=True, null=True)

    department = models.CharField(max_length=200, blank=True, null=True)

    training_type = models.ForeignKey(
        TrainingType,
        on_delete=models.CASCADE,
        blank=True,
        null=True
    )

    training_from = models.DateField()

    training_to = models.DateField()

    certificate_number = models.CharField(
        max_length=50,
        blank=True,
        null=True,
        unique=True
    )

    modules = models.ManyToManyField(
        Module,
        blank=True
    )

    created_at = models.DateTimeField(default=timezone.now)

    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):

        if not self.certificate_number:

            year = self.training_from.year

            count = Participant.objects.filter(
                training_from__year=year
            ).count() + 1

            prefix = "TR"

            if self.training_type:

                name = self.training_type.name.lower()

                if "recurrent" in name:
                    prefix = "FDR"

                elif "human" in name:
                    prefix = "HF"

                elif "initial" in name:
                    prefix = "FDI"

            self.certificate_number = f"{prefix}-{count:05d}-{year}"

        super().save(*args, **kwargs)

    def __str__(self):
        return self.participant_name