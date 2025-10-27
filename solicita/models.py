"""
Modelos do Sistema Solicita
Implementa todos os requisitos funcionais definidos no PRD
"""
from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError


# ============================================================================
# CATÁLOGOS DE SERVIÇOS (RF01, RF02)
# ============================================================================

class TipoServico(models.Model):
    """RF01: Gerenciar Tipos de Serviço"""
    nome = models.CharField(max_length=200, unique=True)
    descricao = models.TextField(blank=True, null=True)
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Tipo de Serviço'
        verbose_name_plural = 'Tipos de Serviço'
        ordering = ['nome']
    
    def __str__(self):
        return self.nome


class Servico(models.Model):
    """RF02: Gerenciar Serviços"""
    nome = models.CharField(max_length=200, unique=True)
    descricao = models.TextField(blank=True, null=True)
    tipo_servico = models.ForeignKey(
        TipoServico,
        on_delete=models.PROTECT,
        related_name='servicos'
    )
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Serviço'
        verbose_name_plural = 'Serviços'
        ordering = ['tipo_servico', 'nome']
    
    def __str__(self):
        return f"{self.tipo_servico.nome} - {self.nome}"


# ============================================================================
# RECURSOS (RF18, RF19)
# ============================================================================

class TipoRecurso(models.Model):
    """RF18: Gerenciar Tipos de Recurso"""
    nome = models.CharField(max_length=200, unique=True)
    descricao = models.TextField(blank=True, null=True)
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Tipo de Recurso'
        verbose_name_plural = 'Tipos de Recurso'
        ordering = ['nome']
    
    def __str__(self):
        return self.nome


class Recurso(models.Model):
    """RF19: Gerenciar Recursos (categorizados)"""
    nome = models.CharField(max_length=200, unique=True)
    descricao = models.TextField(blank=True, null=True)
    tipo_recurso = models.ForeignKey(
        TipoRecurso,
        on_delete=models.PROTECT,
        related_name='recursos'
    )
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Recurso'
        verbose_name_plural = 'Recursos'
        ordering = ['tipo_recurso', 'nome']
    
    def __str__(self):
        return f"{self.tipo_recurso.nome} - {self.nome}"


# ============================================================================
# PRODUTOS (RF23)
# ============================================================================

class Produto(models.Model):
    """RF23: Gerenciar Produtos"""
    nome = models.CharField(max_length=200, unique=True)
    descricao = models.TextField(blank=True, null=True)
    unidade_medida = models.CharField(max_length=50, blank=True, null=True)
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Produto'
        verbose_name_plural = 'Produtos'
        ordering = ['nome']
    
    def __str__(self):
        return self.nome


# ============================================================================
# EPIs (RF24, RF25)
# ============================================================================

class TipoEPI(models.Model):
    """RF24: Gerenciar Tipos de EPI"""
    nome = models.CharField(max_length=200, unique=True)
    descricao = models.TextField(blank=True, null=True)
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Tipo de EPI'
        verbose_name_plural = 'Tipos de EPI'
        ordering = ['nome']
    
    def __str__(self):
        return self.nome


class EPI(models.Model):
    """RF25: Gerenciar EPIs (categorizados)"""
    nome = models.CharField(max_length=200, unique=True)
    descricao = models.TextField(blank=True, null=True)
    tipo_epi = models.ForeignKey(
        TipoEPI,
        on_delete=models.PROTECT,
        related_name='epis'
    )
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'EPI'
        verbose_name_plural = 'EPIs'
        ordering = ['tipo_epi', 'nome']
    
    def __str__(self):
        return f"{self.tipo_epi.nome} - {self.nome}"


# ============================================================================
# ASSOCIAÇÕES SERVIÇO-RECURSOS-PRODUTOS-EPIS (RF03, RF04, RF05)
# ============================================================================

class ServicoRecurso(models.Model):
    """RF03: Associar Recursos a Serviços"""
    servico = models.ForeignKey(
        Servico,
        on_delete=models.PROTECT,
        related_name='servico_recursos'
    )
    recurso = models.ForeignKey(
        Recurso,
        on_delete=models.PROTECT,
        related_name='recurso_servicos'
    )
    quantidade = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=1
    )
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Serviço-Recurso'
        verbose_name_plural = 'Serviços-Recursos'
        unique_together = ['servico', 'recurso']
        ordering = ['servico', 'recurso']
    
    def __str__(self):
        return f"{self.servico.nome} - {self.recurso.nome} ({self.quantidade})"


class ServicoProduto(models.Model):
    """RF04: Associar Produtos a Serviços"""
    servico = models.ForeignKey(
        Servico,
        on_delete=models.PROTECT,
        related_name='servico_produtos'
    )
    produto = models.ForeignKey(
        Produto,
        on_delete=models.PROTECT,
        related_name='produto_servicos'
    )
    quantidade = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=1
    )
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Serviço-Produto'
        verbose_name_plural = 'Serviços-Produtos'
        unique_together = ['servico', 'produto']
        ordering = ['servico', 'produto']
    
    def __str__(self):
        return f"{self.servico.nome} - {self.produto.nome} ({self.quantidade})"


class ServicoEPI(models.Model):
    """RF05: Associar EPIs a Serviços"""
    servico = models.ForeignKey(
        Servico,
        on_delete=models.PROTECT,
        related_name='servico_epis'
    )
    epi = models.ForeignKey(
        EPI,
        on_delete=models.PROTECT,
        related_name='epi_servicos'
    )
    quantidade = models.IntegerField(default=1)
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Serviço-EPI'
        verbose_name_plural = 'Serviços-EPIs'
        unique_together = ['servico', 'epi']
        ordering = ['servico', 'epi']
    
    def __str__(self):
        return f"{self.servico.nome} - {self.epi.nome} ({self.quantidade})"


# ============================================================================
# HIERARQUIA FÍSICA - LOCAIS (RF16, RF17)
# ============================================================================

class Area(models.Model):
    """RF16: Gerenciar Áreas"""
    nome = models.CharField(max_length=200, unique=True)
    descricao = models.TextField(blank=True, null=True)
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Área'
        verbose_name_plural = 'Áreas'
        ordering = ['nome']
    
    def __str__(self):
        return self.nome


class Talhao(models.Model):
    """RF17: Gerenciar Talhões (vinculados a áreas)"""
    nome = models.CharField(max_length=200)
    descricao = models.TextField(blank=True, null=True)
    area = models.ForeignKey(
        Area,
        on_delete=models.PROTECT,
        related_name='talhoes'
    )
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Talhão'
        verbose_name_plural = 'Talhões'
        unique_together = ['area', 'nome']
        ordering = ['area', 'nome']
    
    def __str__(self):
        return f"{self.area.nome} - {self.nome}"


# ============================================================================
# HIERARQUIA ORGANIZACIONAL - SETORES (RF20, RF21, RF22)
# ============================================================================

class SuperSetor(models.Model):
    """RF20: Gerenciar Super-Setores"""
    nome = models.CharField(max_length=200, unique=True)
    descricao = models.TextField(blank=True, null=True)
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Super-Setor'
        verbose_name_plural = 'Super-Setores'
        ordering = ['nome']
    
    def __str__(self):
        return self.nome


class Setor(models.Model):
    """RF21: Gerenciar Setores"""
    nome = models.CharField(max_length=200)
    descricao = models.TextField(blank=True, null=True)
    super_setor = models.ForeignKey(
        SuperSetor,
        on_delete=models.PROTECT,
        related_name='setores'
    )
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Setor'
        verbose_name_plural = 'Setores'
        unique_together = ['super_setor', 'nome']
        ordering = ['super_setor', 'nome']
    
    def __str__(self):
        return f"{self.super_setor.nome} - {self.nome}"


class SubSetor(models.Model):
    """RF22: Gerenciar Sub-Setores"""
    nome = models.CharField(max_length=200)
    descricao = models.TextField(blank=True, null=True)
    setor = models.ForeignKey(
        Setor,
        on_delete=models.PROTECT,
        related_name='subsetores'
    )
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Sub-Setor'
        verbose_name_plural = 'Sub-Setores'
        unique_together = ['setor', 'nome']
        ordering = ['setor', 'nome']
    
    def __str__(self):
        return f"{self.setor.super_setor.nome} - {self.setor.nome} - {self.nome}"


# ============================================================================
# PRODUÇÃO E ETAPAS (RF06, RF07, RF08)
# ============================================================================

class Producao(models.Model):
    """RF06: Gerenciar Produções"""
    nome = models.CharField(max_length=200, unique=True)
    descricao = models.TextField(blank=True, null=True)
    data_inicio = models.DateField(blank=True, null=True)
    data_fim = models.DateField(blank=True, null=True)
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Produção'
        verbose_name_plural = 'Produções'
        ordering = ['-data_cadastro']
    
    def __str__(self):
        return self.nome


class EtapaProducao(models.Model):
    """RF07: Gerenciar Etapas de uma Produção"""
    nome = models.CharField(max_length=200)
    descricao = models.TextField(blank=True, null=True)
    producao = models.ForeignKey(
        Producao,
        on_delete=models.PROTECT,
        related_name='etapas'
    )
    ordem = models.IntegerField(default=0)
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Etapa de Produção'
        verbose_name_plural = 'Etapas de Produção'
        unique_together = ['producao', 'nome']
        ordering = ['producao', 'ordem', 'nome']
    
    def __str__(self):
        return f"{self.producao.nome} - Etapa {self.ordem}: {self.nome}"


class EtapaServico(models.Model):
    """RF08: Associar serviços a etapas"""
    etapa = models.ForeignKey(
        EtapaProducao,
        on_delete=models.PROTECT,
        related_name='etapa_servicos'
    )
    servico = models.ForeignKey(
        Servico,
        on_delete=models.PROTECT,
        related_name='servico_etapas'
    )
    ordem = models.IntegerField(default=0)
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Etapa-Serviço'
        verbose_name_plural = 'Etapas-Serviços'
        unique_together = ['etapa', 'servico']
        ordering = ['etapa', 'ordem', 'servico']
    
    def __str__(self):
        return f"{self.etapa.nome} - {self.servico.nome}"


# ============================================================================
# ORDEM DE SERVIÇO (RF09, RF10, RF11, RF12)
# ============================================================================

class OrdemServico(models.Model):
    """RF09: Gerenciar Ordens de Serviço"""
    numero = models.CharField(max_length=50, unique=True)
    descricao = models.TextField(blank=True, null=True)
    producao = models.ForeignKey(
        Producao,
        on_delete=models.PROTECT,
        related_name='ordens_servico'
    )
    talhao = models.ForeignKey(
        Talhao,
        on_delete=models.PROTECT,
        related_name='ordens_servico',
        verbose_name='Local (Talhão)'
    )
    solicitante = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
        related_name='ordens_solicitadas'
    )
    data_prevista = models.DateField(blank=True, null=True)
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Ordem de Serviço'
        verbose_name_plural = 'Ordens de Serviço'
        ordering = ['-data_cadastro', 'numero']
    
    def __str__(self):
        return f"OS {self.numero} - {self.producao.nome}"
    
    def get_status_atual(self):
        """Retorna o andamento mais recente"""
        return self.andamentos.order_by('-data_cadastro').first()


class OSServico(models.Model):
    """RF10: Gerenciar os Serviços de uma OS"""
    ordem_servico = models.ForeignKey(
        OrdemServico,
        on_delete=models.PROTECT,
        related_name='os_servicos'
    )
    servico = models.ForeignKey(
        Servico,
        on_delete=models.PROTECT,
        related_name='servico_os'
    )
    data_prevista = models.DateField(blank=True, null=True)
    observacoes = models.TextField(blank=True, null=True)
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'OS-Serviço'
        verbose_name_plural = 'OS-Serviços'
        unique_together = ['ordem_servico', 'servico']
        ordering = ['ordem_servico', 'servico']
    
    def __str__(self):
        return f"{self.ordem_servico.numero} - {self.servico.nome}"


class OSServicoPessoa(models.Model):
    """RF11: Gerenciar a atribuição de múltiplos usuários a um serviço de OS"""
    os_servico = models.ForeignKey(
        OSServico,
        on_delete=models.PROTECT,
        related_name='pessoas_atribuidas'
    )
    pessoa = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
        related_name='servicos_atribuidos'
    )
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'OS-Serviço-Pessoa'
        verbose_name_plural = 'OS-Serviços-Pessoas'
        unique_together = ['os_servico', 'pessoa']
        ordering = ['os_servico', 'pessoa']
    
    def __str__(self):
        return f"{self.os_servico} - {self.pessoa.get_full_name() or self.pessoa.username}"


class OSRecurso(models.Model):
    """RF12: Gerenciar os Recursos alocados para uma OS"""
    ordem_servico = models.ForeignKey(
        OrdemServico,
        on_delete=models.PROTECT,
        related_name='os_recursos'
    )
    recurso = models.ForeignKey(
        Recurso,
        on_delete=models.PROTECT,
        related_name='recurso_os'
    )
    quantidade = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=1
    )
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'OS-Recurso'
        verbose_name_plural = 'OS-Recursos'
        unique_together = ['ordem_servico', 'recurso']
        ordering = ['ordem_servico', 'recurso']
    
    def __str__(self):
        return f"{self.ordem_servico.numero} - {self.recurso.nome} ({self.quantidade})"


# ============================================================================
# ANDAMENTO E RASTREAMENTO (RF13, RF14, RF15)
# ============================================================================

class Andamento(models.Model):
    """RF13: Gerenciar o Andamento (status) da OS"""
    
    STATUS_CHOICES = [
        ('aguardando', 'Aguardando'),
        ('em_execucao', 'Em Execução'),
        ('pausada', 'Pausada'),
        ('concluida', 'Concluída'),
        ('cancelada', 'Cancelada'),
    ]
    
    ordem_servico = models.ForeignKey(
        OrdemServico,
        on_delete=models.PROTECT,
        related_name='andamentos'
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='aguardando'
    )
    observacoes = models.TextField(blank=True, null=True)
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Andamento'
        verbose_name_plural = 'Andamentos'
        ordering = ['ordem_servico', '-data_cadastro']
    
    def __str__(self):
        return f"{self.ordem_servico.numero} - {self.get_status_display()} ({self.data_cadastro.strftime('%d/%m/%Y %H:%M')})"
    
    def clean(self):
        """Valida transições de status"""
        if self.pk is None:  # Novo registro
            ultimo_andamento = self.ordem_servico.andamentos.order_by('-data_cadastro').first()
            if ultimo_andamento:
                status_atual = ultimo_andamento.status
                novo_status = self.status
                
                # Define transições válidas
                transicoes_validas = {
                    'aguardando': ['em_execucao', 'cancelada'],
                    'em_execucao': ['pausada', 'concluida', 'cancelada'],
                    'pausada': ['em_execucao', 'cancelada'],
                    'concluida': [],
                    'cancelada': [],
                }
                
                if novo_status not in transicoes_validas.get(status_atual, []):
                    raise ValidationError(
                        f"Transição inválida: não é possível mudar de '{ultimo_andamento.get_status_display()}' para '{self.get_status_display()}'"
                    )


class AndamentoPessoa(models.Model):
    """RF14: Gerenciar usuários responsáveis por um registro de Andamento"""
    andamento = models.ForeignKey(
        Andamento,
        on_delete=models.PROTECT,
        related_name='pessoas_responsaveis'
    )
    pessoa = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
        related_name='andamentos_responsavel'
    )
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Andamento-Pessoa'
        verbose_name_plural = 'Andamentos-Pessoas'
        unique_together = ['andamento', 'pessoa']
        ordering = ['andamento', 'pessoa']
    
    def __str__(self):
        return f"{self.andamento} - {self.pessoa.get_full_name() or self.pessoa.username}"


class Tempo(models.Model):
    """RF15: Registrar eventos de Tempo"""
    
    TIPO_CHOICES = [
        ('inicio', 'Início'),
        ('pausa', 'Pausa'),
        ('retomada', 'Retomada'),
        ('fim', 'Fim'),
    ]
    
    andamento = models.ForeignKey(
        Andamento,
        on_delete=models.PROTECT,
        related_name='tempos'
    )
    tipo = models.CharField(
        max_length=20,
        choices=TIPO_CHOICES
    )
    data_hora = models.DateTimeField(auto_now_add=True)
    observacoes = models.TextField(blank=True, null=True)
    
    class Meta:
        verbose_name = 'Tempo'
        verbose_name_plural = 'Tempos'
        ordering = ['andamento', 'data_hora']
    
    def __str__(self):
        return f"{self.andamento.ordem_servico.numero} - {self.get_tipo_display()} ({self.data_hora.strftime('%d/%m/%Y %H:%M')})"
    
    def clean(self):
        """Valida sequência lógica de eventos de tempo"""
        if self.pk is None:  # Novo registro
            ultimo_tempo = self.andamento.tempos.order_by('-data_hora').first()
            if ultimo_tempo:
                tipo_atual = ultimo_tempo.tipo
                novo_tipo = self.tipo
                
                # Define sequências válidas
                sequencias_validas = {
                    'inicio': ['pausa', 'fim'],
                    'pausa': ['retomada'],
                    'retomada': ['pausa', 'fim'],
                    'fim': [],
                }
                
                if novo_tipo not in sequencias_validas.get(tipo_atual, []):
                    raise ValidationError(
                        f"Sequência inválida: não é possível registrar '{self.get_tipo_display()}' após '{ultimo_tempo.get_tipo_display()}'"
                    )
            elif self.tipo != 'inicio':
                raise ValidationError(
                    "O primeiro evento de tempo deve ser 'Início'"
                )
