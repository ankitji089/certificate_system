from django.contrib import admin
from .models import TrainingType, Module, Participant


@admin.register(TrainingType)
class TrainingTypeAdmin(admin.ModelAdmin):

    list_display = ('id', 'name', 'created_at')


@admin.register(Module)
class ModuleAdmin(admin.ModelAdmin):

    list_display = ('id', 'name', 'created_at')


@admin.register(Participant)
class ParticipantAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'participant_name',
        'company',
        'department',
        'training_type',
        'training_from',
        'training_to',
        'certificate_number'
    )

    search_fields = (
        'participant_name',
        'company'
    )