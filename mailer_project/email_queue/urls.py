from django.urls import path
from . import views

app_name = 'email_queue'

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('upload/', views.upload_excel, name='upload_excel'),
    path('queue/', views.email_queue_view, name='email_queue_view'),
    path('template/create/', views.create_template, name='create_template'),
    path('compose/', views.compose_email, name='compose_email'),
    path('send-all/', views.send_all_emails, name='send_all_emails'),
    path('recipients/', views.recipient_list, name='recipient_list'),
    path('recipient/<int:recipient_id>/delete/', views.delete_recipient, name='delete_recipient'),
]
