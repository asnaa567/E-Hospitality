from django.db import models
from django.contrib.auth.models import User


# -------------------
# PATIENT MODULE
# -------------------

class Patient(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)

    age = models.IntegerField()

    gender = models.CharField(max_length=10)

    phone = models.CharField(max_length=15)

    address = models.TextField()

    def __str__(self):
        return self.user.username



# -------------------
# DOCTOR MODULE
# -------------------

class Doctor(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)

    name = models.CharField(max_length=100)

    specialization = models.CharField(max_length=100)

    phone = models.CharField(max_length=15)

    email = models.EmailField(blank=True, null=True)

    def __str__(self):
        return self.name if self.name else self.user.username



# -------------------
# DEPARTMENT MODULE
# -------------------

class Department(models.Model):

    name = models.CharField(max_length=100)

    description = models.TextField(blank=True)

    def __str__(self):
        return self.name



# -------------------
# FACILITY MANAGEMENT
# -------------------

class Facility(models.Model):

    name = models.CharField(max_length=100)

    location = models.CharField(max_length=100)

    department = models.ForeignKey(Department, on_delete=models.CASCADE)

    def __str__(self):
        return self.name



# -------------------
# APPOINTMENT MODULE
# -------------------

class Appointment(models.Model):

    patient = models.CharField(max_length=100)

    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)

    date = models.DateField()

    time = models.TimeField()

    status = models.CharField(max_length=20, default="Scheduled")

    def __str__(self):
        return f"{self.patient} - {self.doctor} ({self.date})"



# -------------------
# MEDICAL HISTORY
# -------------------

class MedicalHistory(models.Model):

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)

    diagnosis = models.TextField()

    medications = models.TextField()

    allergies = models.TextField()

    treatment = models.TextField()

    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"History of {self.patient}"



# -------------------
# E-PRESCRIPTION
# -------------------

class Prescription(models.Model):

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)

    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)

    medicine = models.TextField()

    notes = models.TextField()

    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"Prescription - {self.patient}"



# -------------------
# BILLING SYSTEM
# -------------------

class Bill(models.Model):

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)

    amount = models.DecimalField(max_digits=10, decimal_places=2)

    status = models.CharField(max_length=20, default="Pending")

    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"Bill - {self.patient}"



# -------------------
# HEALTH EDUCATION
# -------------------

class HealthResource(models.Model):

    title = models.CharField(max_length=200)

    content = models.TextField()

    def __str__(self):
        return self.title