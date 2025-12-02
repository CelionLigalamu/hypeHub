from django.forms import ModelForm
from .models import event

class eventForm(ModelForm):
    class Meta: 
        model = event
        fields = '__all__'