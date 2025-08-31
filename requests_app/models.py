from django.db import models

# Create your models here.

class Request_Item(models.Model):

    Request_kind_choices = [
        ("PR" , "Problem Report"),
        ("WR_NEW","WR - Create New Functionality"),
        ("WR_UPDATE","WR - Update Existing Functionality"),
        ("SER" , "Service Request") ,
    ]

    Client_version_active_choices = [
        ("RMv1","Only in RMv1"),
        ("RMv2","Only in RMv2"),
        ("RMv3","Only in RMv3"),
        ("RMv2_RMv3","In both RMv2 and RMv3"),
    ]

    State_of_issue_choices = [
        ("RMv3","Issue in RMv3 (RMv2 correct)"),
        ("RMv2","Issue in RMv2 (RMv3 correct)"),
        ("Both","Issue in both RMv2 and RMv3"),

    ]

    Issue_category_choices = [
        ("MODEL","model"),
        ("REPORT","Report"),
        ("INDEX","Index Program Issue"),
        ("ACCESS","Site Access Issue"),
        ("ENQUIRY","Enquiry - Information Related"),
        ("OTHER","Other"),
    ]

    # Status_Choices = [
    #     ("OPEN","Open"),
    #     ("IN_PROGRESS","In Progress"),
    #     ("CLOSED","Closed"),
    # ]

    request_kind = models.CharField(max_length=15 , choices=Request_kind_choices)
    client_name = models.CharField(max_length=255 , db_index=True)
    client_number = models.CharField(max_length=10 , db_index= True)
    client_active_on = models.CharField(max_length=15 , choices=Client_version_active_choices)
    state_of_issue = models.CharField(max_length=15 , choices=State_of_issue_choices)

    issue_category = models.CharField(max_length=15 , choices=Issue_category_choices)
    dt_name = models.CharField(max_length=255 , blank = True ) #just keeping it optional for now depending on issue category , if need to make it mandatory remove blank=true
    model_name = models.CharField(max_length=255 , blank=True)
    issue_description = models.TextField(blank=True) # Again just for time being ,leaving it optional

    problematic_col = models.BooleanField(default=False)
    required_files_attached = models.BooleanField(default=False)
    steps_to_replicate = models.TextField(blank=True)
    additional_info = models.TextField(blank=True)

    #Workflow 

    # status = models.CharField(max_length=15 , choices=Status_Choices,default="OPEN")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return f"[{self.request_kind}]  {self.client_name} - {self.issue_category}"
    
class Attachment(models.Model):
    request = models.ForeignKey(Request_Item, related_name= "attachment" , on_delete=models.CASCADE)
    file = models.FileField(upload_to= "attachments/%y/%m/%d/")
    uploaded_at = models.DateTimeField(auto_now_add = True)
    
    def __str__(self):
        return f"Attachment for {self.request_id} - {self.file.name}"