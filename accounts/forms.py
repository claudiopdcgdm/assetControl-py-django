
from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from django.contrib.auth.forms import AuthenticationForm

User = get_user_model()



class LoginForm(AuthenticationForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['username'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Usuário',
            'autofocus': True
        })

        self.fields['password'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Senha'
        })
class UserForm(UserCreationForm):

    class Meta:
        model = User
        fields = [
            'username',
            'first_name',
            'last_name',
            'is_staff',
            'is_active',
            'email',
            'password1',
            'password2',
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'form-control'
            })

        self.fields['username'].widget.attrs.update({
            'placeholder': 'Nome de usuário'
        })

        self.fields['first_name'].widget.attrs.update({
            'placeholder': 'Nome'
        })

        self.fields['last_name'].widget.attrs.update({
            'placeholder': 'Sobrenome'
        })

        self.fields['is_staff'].widget.attrs.update({
            'class': 'custom-control-input'
        })
        
        self.fields['is_active'].widget.attrs.update({
            'class': 'custom-control-input'
        })
        

        self.fields['email'].widget.attrs.update({
            'placeholder': 'Email'
        })

        self.fields['password1'].widget.attrs.update({
            'placeholder': 'Senha'
        })

        self.fields['password2'].widget.attrs.update({
            'placeholder': 'Confirme a senha'
        })
        
    def save(self, commit=True):
            user = super().save(commit=False)
    
            password = self.cleaned_data.get('password1')
    
            if password:
                user.set_password(password)
    
            if commit:
                user.save()
    
            return user

class UserUpdateForm(forms.ModelForm):

    password1 = forms.CharField(
        label='Nova senha',
        required=False,
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Digite uma nova senha'
        })
    )

    password2 = forms.CharField(
        label='Confirme a nova senha',
        required=False,
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirme a nova senha'
        })
    )

    class Meta:
        model = User
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'is_staff',
            'is_active'
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'form-control'
            })

        self.fields['username'].disabled = True

        self.fields['is_staff'].widget.attrs.update({
            'class': 'custom-control-input'
        })

    def clean(self):
        cleaned_data = super().clean()

        password1 = cleaned_data.get('password1')
        password2 = cleaned_data.get('password2')

        if password1 or password2:
            if password1 != password2:
                raise forms.ValidationError(
                    'As senhas informadas não são iguais.'
                )

        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)

        password = self.cleaned_data.get('password1')

        if password:
            user.set_password(password)

        if commit:
            user.save()

        return user