from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ("username",)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Change username to look like Email
        self.fields['username'].label = "Email"
        self.fields['username'].widget = forms.EmailInput(attrs={'class': 'form-control', 'autofocus': True})
        self.fields['username'].help_text = ""
        
        # Remove help text from all fields (especially passwords)
        for field_name in self.fields:
            self.fields[field_name].help_text = None
            self.fields[field_name].widget.attrs.update({'class': 'form-control'})
