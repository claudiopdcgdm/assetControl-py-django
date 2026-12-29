from django import forms
from .models import Sector
from assets.models import Assets
from django.db.models import Q

class SectorForm(forms.ModelForm):
    
    check = forms.BooleanField(
        required=False,
    )

    equipments = forms.ModelMultipleChoiceField(
        queryset=Assets.objects.none(),
        required=False,
        widget=forms.SelectMultiple(attrs={
            'class': 'form-control select2',
            'id': 'id_equipments',
            'data-placeholder': 'Selecione os ativos...'
        })
    )


    class Meta:
        model = Sector

        fields = [
            'wharehouse',
            'sector_name',
            'internal_address',
            'floor',
            'post_work',
            'station',
            'client',
            'description',
            'isActive'
        ]

        widgets = {

            'wharehouse': forms.Select(attrs={
                'class': 'form-control',
                'placeholder': 'Selecione',
                'id': 'id_wharehouse',
                
            }),
            
            'sector_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nome setor',
                'id': 'id_sector_name',
                'data-uppercase': 'true'
            }),
            
            'internal_address': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Localidade',
                'readonly': True,
                'id': 'id_internal_address'
            }),
            
            'floor': forms.Select(attrs={
                'class': 'form-control',
                'id': 'id_floor',
                
            }),
            
            'post_work': forms.Select(attrs={
                'class': 'form-control',
                'id': 'id_post_work'
            }),

            'station': forms.Select(attrs={
                'class': 'form-control',
                'id': 'id_station'
            }),

            'client': forms.Select(attrs={
                'class': 'form-control select2',
                'placeholder': 'Selecione',
                'data-field': 'generic-select',
                'data-target': 'id_client'
            }),

            'description': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Descrição',
                'data-uppercase': 'true'
            }),
                        
            'isActive': forms.CheckboxInput(attrs={
                'class': ''
            })
        }
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if self.instance.pk:

            self.fields['equipments'].queryset = (
                Assets.objects.filter(
                    Q(sector__isnull=True) |
                    Q(sector_id=self.instance.pk)
                ).distinct().order_by('internal_code')
            )

            self.fields['equipments'].initial = Assets.objects.filter(
                sector_id=self.instance.pk
            )

        else:

            self.fields['equipments'].queryset = (
                Assets.objects.filter(
                    sector__isnull=True
                ).order_by('internal_code')
            )