from django.contrib import admin
from .models import MessageTemplate, Recipient, EmailQueue, UploadSession

admin.site.register(MessageTemplate)
admin.site.register(Recipient)
admin.site.register(EmailQueue)
admin.site.register(UploadSession)
