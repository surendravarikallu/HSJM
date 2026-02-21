from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, StudentProfile, ClientProfile
from django.db import transaction

class StudentRegistrationForm(UserCreationForm):
    college_email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=30)
    last_name = forms.CharField(max_length=30)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'first_name', 'last_name', 'college_email')

    @transaction.atomic
    def save(self):
        user = super().save(commit=False)
        user.role = 'STUDENT'
        user.save()
        # signal automatically creates StudentProfile, we just need to update it
        user.student_profile.college_email = self.cleaned_data.get('college_email')
        user.student_profile.save()
        return user


class ClientRegistrationForm(UserCreationForm):
    first_name = forms.CharField(max_length=30)
    last_name = forms.CharField(max_length=30)
    company_name = forms.CharField(max_length=100, required=False)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'first_name', 'last_name', 'company_name')

    @transaction.atomic
    def save(self):
        user = super().save(commit=False)
        user.role = 'CLIENT'
        user.save()
        # signal automatically creates ClientProfile, update it
        user.client_profile.company_name = self.cleaned_data.get('company_name')
        user.client_profile.save()
        return user


class UserEditForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email')

class StudentProfileEditForm(forms.ModelForm):
    class Meta:
        model = StudentProfile
        fields = ('skills', 'portfolio_url', 'resume', 'bio')
        widgets = {
            'skills': forms.TextInput(attrs={'placeholder': 'e.g., Python, Graphic Design'}),
            'bio': forms.Textarea(attrs={'rows': 4}),
        }

class ClientProfileEditForm(forms.ModelForm):
    class Meta:
        model = ClientProfile
        fields = ('company_name', 'phone_number')
