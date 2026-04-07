from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Users, Plans, Subscriptions,CampaignHistory,Campaigns, Payments, CampaignConditions

admin.site.register(Users)
admin.site.register(Plans)
admin.site.register(Subscriptions)
admin.site.register(CampaignHistory)
admin.site.register(Campaigns)
admin.site.register(Payments)
admin.site.register(CampaignConditions)
# admin.site.register(CampaignHistory)

