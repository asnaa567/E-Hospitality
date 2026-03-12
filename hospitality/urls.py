from django.urls import path
from . import views

urlpatterns=[

path('',views.home),

path('patient_dashboard/',views.patient_dashboard),
path('book_appointment/',views.book_appointment),
path('cancel/<int:id>/',views.cancel_appointment),

path('doctor_dashboard/',views.doctor_dashboard),
path('prescription/',views.add_prescription),

path('admin_dashboard/',views.admin_dashboard)

]