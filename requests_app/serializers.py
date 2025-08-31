from rest_framework import serializers
from .models import Request_Item, Attachment

class AttachmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attachment
        fields = ["id" , "file" , "uploaded_at"]

class RequestItemSerializer(serializers.ModelSerializer):
    attachments = AttachmentSerializer(many = True , read_only = True)

    class Meta:
        model = Request_Item
        fields = "__all__"

    # def validate(self,data):
    #     client_active = data.get("client_active_on ")
    ##### Can put some business logic here to make a mandatory combination e.g active_on != sth and state = sth 