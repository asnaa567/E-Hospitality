from django.shortcuts import render, redirect
from .models import *
from .forms import *


def home(request):
    return render(request, "home.html")


# --------------------
# PATIENT MODULE
# --------------------

def patient_dashboard(request):

    appointments = Appointment.objects.all()
    bills = Bill.objects.all()
    resources = HealthResource.objects.all()

    return render(request, "patient_dashboard.html",
    {
        "appointments": appointments,
        "bills": bills,
        "resources": resources
    })


def book_appointment(request):

    form = AppointmentForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('/patient_dashboard')

    return render(request, "appointment_form.html", {"form": form})


def cancel_appointment(request, id):

    appt = Appointment.objects.get(id=id)
    appt.status = "Cancelled"
    appt.save()

    return redirect('/patient_dashboard')


# --------------------
# DOCTOR MODULE
# --------------------

def doctor_dashboard(request):

    doctors = Doctor.objects.all()
    appointments = Appointment.objects.all()

    return render(request, "doctor_dashboard.html",
    {
        "doctors": doctors,
        "appointments": appointments
    })


def add_prescription(request):

    form = PrescriptionForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('/doctor_dashboard')

    return render(request, "prescription_form.html", {"form": form})


# --------------------
# ADMIN MODULE
# --------------------

def admin_dashboard(request):

    patients = Patient.objects.all()
    doctors = Doctor.objects.all()
    appointments = Appointment.objects.all()

    return render(request, "admin_dashboard.html",
    {
        "patients": patients,
        "doctors": doctors,
        "appointments": appointments
    })