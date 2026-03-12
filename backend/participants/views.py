from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.template.loader import render_to_string
from django.conf import settings
from xhtml2pdf import pisa
from datetime import datetime, timedelta
from urllib.parse import urlparse
import os

from .models import Participant, Module, TrainingType


# Dashboard
def dashboard(request):

    participants = Participant.objects.all()

    return render(
        request,
        "participants/list.html",
        {"participants": participants}
    )


# Add Participant
def add_participant(request):

    training_types = TrainingType.objects.all()
    modules = Module.objects.all()

    if request.method == "POST":

        name = request.POST.get("name")
        company = request.POST.get("company")
        department = request.POST.get("department")

        training_type_id = request.POST.get("training_type")

        date_from = request.POST.get("date_from")
        date_to = request.POST.get("date_to")

        training_from = datetime.strptime(date_from, "%Y-%m-%d").date()
        training_to = datetime.strptime(date_to, "%Y-%m-%d").date()

        training_type = TrainingType.objects.get(id=training_type_id)

        participant = Participant.objects.create(
            participant_name=name,
            company=company,
            department=department,
            training_type=training_type,
            training_from=training_from,
            training_to=training_to
        )

        selected_modules = request.POST.getlist("modules")

        if selected_modules:
            participant.modules.set(selected_modules)

        return redirect("/")

    return render(
        request,
        "participants/add.html",
        {
            "training_types": training_types,
            "modules": modules
        }
    )


# Static file handler for xhtml2pdf
def link_callback(uri, rel):

    if uri.startswith('/static/'):
        path = os.path.join(settings.BASE_DIR, uri.replace('/static/', 'static/'))
    else:
        path = os.path.join(settings.BASE_DIR, uri)

    return path


# Generate Certificate
def generate_certificate(request, pk):

    participant = get_object_or_404(Participant, id=pk)

    validity_date = participant.training_to + timedelta(days=365)

    html_string = render_to_string(
        "certificate/certificate_template.html",
        {
            "participant": participant,
            "modules": participant.modules.all(),
            "validity_date": validity_date
        }
    )

    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = "attachment; filename=certificate.pdf"

    pisa.CreatePDF(
        html_string,
        dest=response,
        link_callback=link_callback
    )

    return response