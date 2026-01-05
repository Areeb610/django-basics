from django.urls import path
from . import views

urlpatterns = [
    path("", views.list_students),
    path("<int:student_id>/", views.student_details),
    path("create/", views.create_student),
    path("update/<int:student_id>/", views.student_update),
    path("delete/<int:student_id>/", views.student_delete),
]
