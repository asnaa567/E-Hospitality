from django.forms import ModelForm
from .models import Appointment, Prescription, MedicalHistory


class AppointmentForm(ModelForm):
    class Meta:
        model = Appointment
        fields = ['patient', 'doctor', 'date', 'time']


class PrescriptionForm(ModelForm):
    class Meta:
        model = Prescription
        fields = ['patient', 'doctor', 'medicine', 'notes']


class MedicalHistoryForm(ModelForm):
    class Meta:
        model = MedicalHistory
        fields = ['patient', 'diagnosis', 'medications', 'allergies', 'treatment']