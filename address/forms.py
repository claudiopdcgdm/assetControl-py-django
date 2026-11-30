from django import forms
from .models import Address

class AddressForm(forms.ModelForm):

    class Meta:
        model = Address

        fields = [
            'cep',
            'street',
            'city',
            'federation',
            'country',
        ]

        widgets = {
            'cep': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'CEP'
            }),

            'street': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Rua'
            }),

            'city': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Cidade'
            }),

            'federation': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Unidade Federativa'
            }),

            'country': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'País'
            }),

        }