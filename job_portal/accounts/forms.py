from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserChangeForm
from django.contrib.auth.password_validation import validate_password

from .models import CustomUser


class SignUpForm(forms.ModelForm):
    """Sign up with name, USN, and password."""
    USN = forms.CharField(
        label='USN',
        max_length=254,
        widget=forms.TextInput(attrs={'placeholder': 'Enter your USN', 'autocomplete': 'username'}),
    )
    password = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(attrs={'autocomplete': 'new-password'}),
    )
    password_confirm = forms.CharField(
        label='Confirm password',
        widget=forms.PasswordInput(attrs={'autocomplete': 'new-password'}),
    )

    class Meta:
        model = CustomUser
        fields = ['name', 'USN']

    def clean_USN(self):
        USN = self.cleaned_data['USN'].strip().upper() # Normalized USN
        if CustomUser.objects.filter(USN__iexact=USN).exists():
            raise forms.ValidationError('An account with this USN already exists.')
        return USN

    def clean_password(self):
        password = self.cleaned_data['password']
        validate_password(password)
        return password

    def clean(self):
        data = super().clean()
        p1 = data.get('password')
        p2 = data.get('password_confirm')
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError('Passwords do not match.')
        return data

    def save(self, commit=True):
        user = super().save(commit=False)
        USN = self.cleaned_data['USN']
        user.USN = USN
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user


class USNLoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = 'USN'
        self.fields['username'].widget = forms.TextInput(
            attrs={
                'placeholder': 'Enter your USN',
                'autocomplete': 'username',
            }
        )


class CustomUserChangeForm(UserChangeForm):
    class Meta:
        model = CustomUser
        fields = ('USN', 'name', 'phone', 'skills', 'academic_scores', 'achievements')
