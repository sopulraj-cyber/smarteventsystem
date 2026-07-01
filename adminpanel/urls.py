from django.urls import path
from . import views

urlpatterns = [
    # Admin Dashboard
    path("", views.dashboard, name="admin_dashboard"),

    # Add Event
    path("add-event/", views.add_event, name="add_event"),

    # Manage Events
    path("manage-events/", views.manage_events, name="manage_events"),

    # Students
    path("students/", views.students, name="students"),

    # Edit Event
    path(
        "edit-event/<int:event_id>/",
        views.edit_event,
        name="edit_event",
    ),

    # Delete Event
    path(
        "delete-event/<int:event_id>/",
        views.delete_event,
        name="delete_event",
    ),
]