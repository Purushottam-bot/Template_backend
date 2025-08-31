from django.contrib import admin
from .models import Request_Item, Attachment

# Register your models here.

@admin.register(Request_Item)
class RequestItemAdmin(admin.ModelAdmin):
    list_display = ("id" , "request_kind" , "client_name" , "created_at")
    list_filter = ("request_kind" , "issue_category")
    search_fields = ("client_name" , "client_number")

@admin.register(Attachment)
class AttachmentAdmin(admin.ModelAdmin):
    list_display = ("id" , "request" , "uploaded_at")


