"""
Formulários do Sistema Solicita
"""
from django import forms
from .models import (
    OrdemServico, OSServico, OSRecurso, Andamento, Tempo,
    OSServicoPessoa
)


class OrdemServicoForm(forms.ModelForm):
    """Formulário para Ordem de Serviço"""
    class Meta:
        model = OrdemServico
        fields = ['numero', 'descricao', 'producao', 'talhao', 'data_prevista']
        widgets = {
            'numero': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex: OS-2024-001'
            }),
            'descricao': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Descrição detalhada da ordem de serviço'
            }),
            'producao': forms.Select(attrs={
                'class': 'form-control'
            }),
            'talhao': forms.Select(attrs={
                'class': 'form-control'
            }),
            'data_prevista': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }


class OSServicoForm(forms.ModelForm):
    """Formulário para adicionar serviço à OS"""
    class Meta:
        model = OSServico
        fields = ['servico', 'data_prevista', 'observacoes']
        widgets = {
            'servico': forms.Select(attrs={
                'class': 'form-control'
            }),
            'data_prevista': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'observacoes': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'placeholder': 'Observações sobre este serviço'
            }),
        }


class OSRecursoForm(forms.ModelForm):
    """Formulário para adicionar recurso à OS"""
    class Meta:
        model = OSRecurso
        fields = ['recurso', 'quantidade']
        widgets = {
            'recurso': forms.Select(attrs={
                'class': 'form-control'
            }),
            'quantidade': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.01',
                'min': '0'
            }),
        }


class AndamentoForm(forms.ModelForm):
    """Formulário para mudança de status (andamento)"""
    class Meta:
        model = Andamento
        fields = ['status', 'observacoes']
        widgets = {
            'status': forms.Select(attrs={
                'class': 'form-control'
            }),
            'observacoes': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Observações sobre a mudança de status'
            }),
        }


class TempoForm(forms.ModelForm):
    """Formulário para registro de tempo"""
    class Meta:
        model = Tempo
        fields = ['tipo', 'observacoes']
        widgets = {
            'tipo': forms.Select(attrs={
                'class': 'form-control'
            }),
            'observacoes': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'placeholder': 'Observações sobre este evento'
            }),
        }


class OSServicoPessoaForm(forms.ModelForm):
    """Formulário para atribuir pessoa ao serviço"""
    class Meta:
        model = OSServicoPessoa
        fields = ['pessoa']
        widgets = {
            'pessoa': forms.Select(attrs={
                'class': 'form-control'
            }),
        }
