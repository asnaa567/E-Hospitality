
from django.contrib import admin
from .models import *

admin.site.register(Patient)
admin.site.register(Doctor)
admin.site.register(Department)
admin.site.register(Facility)
admin.site.register(Appointment)
admin.site.register(MedicalHistory)
admin.site.register(Prescription)
admin.site.register(Bill)
admin.site.register(HealthResource)