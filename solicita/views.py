"""
Views do Sistema Solicita
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Count
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from datetime import datetime

from .models import (
    OrdemServico, OSServico, OSRecurso, Andamento, Tempo,
    Producao, Servico, Talhao, Recurso, TipoServico,
    Area, SuperSetor
)
from .forms import (
    OrdemServicoForm, OSServicoForm, OSRecursoForm,
    AndamentoForm, TempoForm
)
from django.http import JsonResponse


# ============================================================================
# PÁGINA INICIAL E DASHBOARD
# ============================================================================

@login_required
def index(request):
    """Página inicial com dashboard"""
    # Estatísticas gerais
    total_os = OrdemServico.objects.count()
    
    # Contar OS por status
    os_aguardando = OrdemServico.objects.filter(
        andamentos__status='aguardando'
    ).distinct().count()
    
    os_em_execucao = OrdemServico.objects.filter(
        andamentos__status='em_execucao'
    ).distinct().count()
    
    os_pausadas = OrdemServico.objects.filter(
        andamentos__status='pausada'
    ).distinct().count()
    
    os_concluidas = OrdemServico.objects.filter(
        andamentos__status='concluida'
    ).distinct().count()
    
    # OSs recentes
    ordens_recentes = OrdemServico.objects.select_related(
        'producao', 'talhao', 'solicitante'
    ).order_by('-data_cadastro')[:10]
    
    # Produções ativas
    producoes_ativas = Producao.objects.filter(
        Q(data_fim__isnull=True) | Q(data_fim__gte=datetime.now().date())
    ).order_by('-data_inicio')[:5]
    
    context = {
        'total_os': total_os,
        'os_aguardando': os_aguardando,
        'os_em_execucao': os_em_execucao,
        'os_pausadas': os_pausadas,
        'os_concluidas': os_concluidas,
        'ordens_recentes': ordens_recentes,
        'producoes_ativas': producoes_ativas,
    }
    
    return render(request, 'solicita/index.html', context)


# ============================================================================
# ORDEM DE SERVIÇO - CRUD
# ============================================================================

class OrdemServicoListView(LoginRequiredMixin, ListView):
    """Lista de Ordens de Serviço"""
    model = OrdemServico
    template_name = 'solicita/ordemservico_list.html'
    context_object_name = 'ordens'
    paginate_by = 20
    
    def get_queryset(self):
        queryset = OrdemServico.objects.select_related(
            'producao', 'talhao', 'talhao__area', 'solicitante'
        ).order_by('-data_cadastro')
        
        # Filtros
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(
                Q(numero__icontains=search) |
                Q(descricao__icontains=search) |
                Q(producao__nome__icontains=search)
            )
        
        producao_id = self.request.GET.get('producao')
        if producao_id:
            queryset = queryset.filter(producao_id=producao_id)
        
        status = self.request.GET.get('status')
        if status:
            queryset = queryset.filter(andamentos__status=status).distinct()
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['producoes'] = Producao.objects.all().order_by('-data_cadastro')
        context['status_choices'] = Andamento.STATUS_CHOICES
        return context


class OrdemServicoDetailView(LoginRequiredMixin, DetailView):
    """Detalhes de uma Ordem de Serviço"""
    model = OrdemServico
    template_name = 'solicita/ordemservico_detail.html'
    context_object_name = 'ordem'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        ordem = self.object
        
        # Serviços da OS
        context['servicos'] = ordem.os_servicos.select_related('servico').all()
        
        # Recursos da OS
        context['recursos'] = ordem.os_recursos.select_related('recurso').all()
        
        # Histórico de andamentos
        context['andamentos'] = ordem.andamentos.prefetch_related(
            'pessoas_responsaveis__pessoa', 'tempos'
        ).order_by('-data_cadastro')
        
        # Status atual
        context['status_atual'] = ordem.get_status_atual()
        
        return context


class OrdemServicoCreateView(LoginRequiredMixin, CreateView):
    """Criar nova Ordem de Serviço"""
    model = OrdemServico
    form_class = OrdemServicoForm
    template_name = 'solicita/ordemservico_form.html'
    success_url = reverse_lazy('solicita:ordemservico_list')
    
    def form_valid(self, form):
        form.instance.solicitante = self.request.user
        response = super().form_valid(form)
        
        # Criar andamento inicial
        Andamento.objects.create(
            ordem_servico=self.object,
            status='aguardando',
            observacoes='OS criada'
        )
        
        messages.success(self.request, f'Ordem de Serviço {self.object.numero} criada com sucesso!')
        return response


class OrdemServicoUpdateView(LoginRequiredMixin, UpdateView):
    """Editar Ordem de Serviço"""
    model = OrdemServico
    form_class = OrdemServicoForm
    template_name = 'solicita/ordemservico_form.html'
    success_url = reverse_lazy('solicita:ordemservico_list')
    
    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, f'Ordem de Serviço {self.object.numero} atualizada com sucesso!')
        return response


# ============================================================================
# ANDAMENTO - Mudança de Status
# ============================================================================

@login_required
def andamento_create(request, pk):
    """Criar novo andamento (mudança de status)"""
    ordem = get_object_or_404(OrdemServico, pk=pk)
    
    if request.method == 'POST':
        form = AndamentoForm(request.POST)
        if form.is_valid():
            try:
                andamento = form.save(commit=False)
                andamento.ordem_servico = ordem
                andamento.full_clean()  # Valida transições de status
                andamento.save()
                
                # Adicionar responsável
                andamento.pessoas_responsaveis.create(pessoa=request.user)
                
                messages.success(request, f'Status alterado para "{andamento.get_status_display()}" com sucesso!')
                return redirect('solicita:ordemservico_detail', pk=ordem.pk)
            except Exception as e:
                messages.error(request, f'Erro ao alterar status: {str(e)}')
        else:
            for error in form.errors.values():
                messages.error(request, error)
    else:
        form = AndamentoForm()
    
    context = {
        'form': form,
        'ordem': ordem,
        'status_atual': ordem.get_status_atual(),
    }
    
    return render(request, 'solicita/andamento_form.html', context)


# ============================================================================
# TEMPO - Registro de Eventos
# ============================================================================

@login_required
def tempo_create(request, andamento_pk):
    """Registrar evento de tempo"""
    andamento = get_object_or_404(Andamento, pk=andamento_pk)
    
    if request.method == 'POST':
        form = TempoForm(request.POST)
        if form.is_valid():
            try:
                tempo = form.save(commit=False)
                tempo.andamento = andamento
                tempo.full_clean()  # Valida sequência de eventos
                tempo.save()
                
                messages.success(request, f'Evento "{tempo.get_tipo_display()}" registrado com sucesso!')
                return redirect('solicita:ordemservico_detail', pk=andamento.ordem_servico.pk)
            except Exception as e:
                messages.error(request, f'Erro ao registrar evento: {str(e)}')
        else:
            for error in form.errors.values():
                messages.error(request, error)
    else:
        form = TempoForm()
    
    context = {
        'form': form,
        'andamento': andamento,
        'ordem': andamento.ordem_servico,
        'ultimo_tempo': andamento.tempos.order_by('-data_hora').first(),
    }
    
    return render(request, 'solicita/tempo_form.html', context)


# ============================================================================
# SERVIÇOS DA OS
# ============================================================================

@login_required
def os_servico_create(request, os_pk):
    """Adicionar serviço à OS"""
    ordem = get_object_or_404(OrdemServico, pk=os_pk)
    
    if request.method == 'POST':
        form = OSServicoForm(request.POST)
        if form.is_valid():
            os_servico = form.save(commit=False)
            os_servico.ordem_servico = ordem
            os_servico.save()
            
            messages.success(request, f'Serviço "{os_servico.servico.nome}" adicionado à OS!')
            return redirect('solicita:ordemservico_detail', pk=ordem.pk)
    else:
        form = OSServicoForm()
    
    context = {
        'form': form,
        'ordem': ordem,
    }
    
    return render(request, 'solicita/os_servico_form.html', context)


# ============================================================================
# RECURSOS DA OS
# ============================================================================

@login_required
def os_recurso_create(request, os_pk):
    """Adicionar recurso à OS"""
    ordem = get_object_or_404(OrdemServico, pk=os_pk)
    
    if request.method == 'POST':
        form = OSRecursoForm(request.POST)
        if form.is_valid():
            os_recurso = form.save(commit=False)
            os_recurso.ordem_servico = ordem
            os_recurso.save()
            
            messages.success(request, f'Recurso "{os_recurso.recurso.nome}" adicionado à OS!')
            return redirect('solicita:ordemservico_detail', pk=ordem.pk)
    else:
        form = OSRecursoForm()
    
    context = {
        'form': form,
        'ordem': ordem,
    }
    
    return render(request, 'solicita/os_recurso_form.html', context)


# ============================================================================
# RELATÓRIOS
# ============================================================================

@login_required
def relatorio_os(request):
    """Relatório de Ordens de Serviço"""
    # Filtros
    data_inicio = request.GET.get('data_inicio')
    data_fim = request.GET.get('data_fim')
    producao_id = request.GET.get('producao')
    status = request.GET.get('status')
    
    ordens = OrdemServico.objects.select_related(
        'producao', 'talhao', 'solicitante'
    ).order_by('-data_cadastro')
    
    if data_inicio:
        ordens = ordens.filter(data_cadastro__gte=data_inicio)
    if data_fim:
        ordens = ordens.filter(data_cadastro__lte=data_fim)
    if producao_id:
        ordens = ordens.filter(producao_id=producao_id)
    if status:
        ordens = ordens.filter(andamentos__status=status).distinct()
    
    context = {
        'ordens': ordens,
        'producoes': Producao.objects.all().order_by('-data_cadastro'),
        'status_choices': Andamento.STATUS_CHOICES,
    }
    
    return render(request, 'solicita/relatorio_os.html', context)


# ============================================================================
# MINHAS ORDENS - Ver OSs onde estou envolvido
# ============================================================================

@login_required
def minhas_ordens(request):
    """Lista de OSs onde o usuário está envolvido"""
    user = request.user
    
    # OSs onde sou solicitante
    ordens_solicitante = OrdemServico.objects.filter(
        solicitante=user
    ).select_related('producao', 'talhao')
    
    # OSs onde estou atribuído como executor
    ordens_executor = OrdemServico.objects.filter(
        os_servicos__pessoas_atribuidas__pessoa=user
    ).distinct().select_related('producao', 'talhao')
    
    # OSs onde registrei andamento
    ordens_andamento = OrdemServico.objects.filter(
        andamentos__pessoas_responsaveis__pessoa=user
    ).distinct().select_related('producao', 'talhao')
    
    # Unir todas (sem duplicatas)
    todas_ordens_ids = set(
        list(ordens_solicitante.values_list('id', flat=True)) +
        list(ordens_executor.values_list('id', flat=True)) +
        list(ordens_andamento.values_list('id', flat=True))
    )
    
    minhas_os = OrdemServico.objects.filter(
        id__in=todas_ordens_ids
    ).select_related('producao', 'talhao', 'solicitante').order_by('-data_cadastro')
    
    # Filtros
    status = request.GET.get('status')
    if status:
        minhas_os = minhas_os.filter(andamentos__status=status).distinct()
    
    context = {
        'minhas_ordens': minhas_os,
        'total': minhas_os.count(),
        'status_choices': Andamento.STATUS_CHOICES,
    }
    
    return render(request, 'solicita/minhas_ordens.html', context)


# ============================================================================
# AÇÕES RÁPIDAS DE TEMPO
# ============================================================================

@login_required
def acao_rapida_tempo(request, os_pk, acao):
    """Ações rápidas: iniciar, pausar, retomar, finalizar"""
    ordem = get_object_or_404(OrdemServico, pk=os_pk)
    
    # Verificar se tem permissão (está envolvido na OS)
    if not (ordem.solicitante == request.user or 
            ordem.os_servicos.filter(pessoas_atribuidas__pessoa=request.user).exists()):
        messages.error(request, 'Você não tem permissão para esta ação.')
        return redirect('solicita:ordemservico_detail', pk=os_pk)
    
    # Pegar o andamento mais recente
    andamento_atual = ordem.get_status_atual()
    
    try:
        if acao == 'iniciar':
            # Criar andamento "em_execucao" se necessário
            if not andamento_atual or andamento_atual.status != 'em_execucao':
                # Se está aguardando, mudar para em_execucao
                if andamento_atual and andamento_atual.status == 'aguardando':
                    andamento = Andamento.objects.create(
                        ordem_servico=ordem,
                        status='em_execucao',
                        observacoes='Iniciado pelo técnico'
                    )
                    andamento.pessoas_responsaveis.create(pessoa=request.user)
                    andamento_atual = andamento
                else:
                    messages.error(request, 'Não é possível iniciar esta OS no status atual.')
                    return redirect('solicita:ordemservico_detail', pk=os_pk)
            
            # Verificar se já tem tempo de início
            ultimo_tempo = andamento_atual.tempos.order_by('-data_hora').first()
            if ultimo_tempo and ultimo_tempo.tipo == 'inicio':
                messages.warning(request, 'Esta OS já foi iniciada.')
            else:
                Tempo.objects.create(
                    andamento=andamento_atual,
                    tipo='inicio',
                    observacoes=f'Iniciado por {request.user.get_full_name() or request.user.username}'
                )
                messages.success(request, '✅ OS iniciada com sucesso!')
        
        elif acao == 'pausar':
            if not andamento_atual or andamento_atual.status != 'em_execucao':
                messages.error(request, 'Apenas OSs em execução podem ser pausadas.')
                return redirect('solicita:ordemservico_detail', pk=os_pk)
            
            ultimo_tempo = andamento_atual.tempos.order_by('-data_hora').first()
            if ultimo_tempo and ultimo_tempo.tipo in ['inicio', 'retomada']:
                Tempo.objects.create(
                    andamento=andamento_atual,
                    tipo='pausa',
                    observacoes=f'Pausado por {request.user.get_full_name() or request.user.username}'
                )
                messages.success(request, '⏸️ OS pausada com sucesso!')
            else:
                messages.error(request, 'Não é possível pausar neste momento.')
        
        elif acao == 'retomar':
            if not andamento_atual or andamento_atual.status != 'em_execucao':
                messages.error(request, 'Apenas OSs em execução podem ser retomadas.')
                return redirect('solicita:ordemservico_detail', pk=os_pk)
            
            ultimo_tempo = andamento_atual.tempos.order_by('-data_hora').first()
            if ultimo_tempo and ultimo_tempo.tipo == 'pausa':
                Tempo.objects.create(
                    andamento=andamento_atual,
                    tipo='retomada',
                    observacoes=f'Retomado por {request.user.get_full_name() or request.user.username}'
                )
                messages.success(request, '▶️ OS retomada com sucesso!')
            else:
                messages.error(request, 'Não é possível retomar neste momento.')
        
        elif acao == 'finalizar':
            if not andamento_atual or andamento_atual.status != 'em_execucao':
                messages.error(request, 'Apenas OSs em execução podem ser finalizadas.')
                return redirect('solicita:ordemservico_detail', pk=os_pk)
            
            ultimo_tempo = andamento_atual.tempos.order_by('-data_hora').first()
            if ultimo_tempo and ultimo_tempo.tipo in ['inicio', 'retomada']:
                # Registrar fim
                Tempo.objects.create(
                    andamento=andamento_atual,
                    tipo='fim',
                    observacoes=f'Finalizado por {request.user.get_full_name() or request.user.username}'
                )
                # Mudar status para concluída
                andamento_concluido = Andamento.objects.create(
                    ordem_servico=ordem,
                    status='concluida',
                    observacoes='OS concluída'
                )
                andamento_concluido.pessoas_responsaveis.create(pessoa=request.user)
                messages.success(request, '✅ OS finalizada com sucesso!')
            else:
                messages.error(request, 'Não é possível finalizar neste momento.')
        
        else:
            messages.error(request, 'Ação inválida.')
    
    except ValidationError as e:
        messages.error(request, f'Erro: {str(e)}')
    except Exception as e:
        messages.error(request, f'Erro inesperado: {str(e)}')
    
    return redirect('solicita:ordemservico_detail', pk=os_pk)
