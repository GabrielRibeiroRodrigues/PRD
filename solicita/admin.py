"""
Configuração do Django Admin para o Sistema Solicita
"""
from django.contrib import admin
from django.utils.html import format_html
from .models import (
    TipoServico, Servico, TipoRecurso, Recurso, Produto, TipoEPI, EPI,
    ServicoRecurso, ServicoProduto, ServicoEPI,
    Area, Talhao, SuperSetor, Setor, SubSetor,
    Producao, EtapaProducao, EtapaServico,
    OrdemServico, OSServico, OSServicoPessoa, OSRecurso,
    Andamento, AndamentoPessoa, Tempo
)


# ============================================================================
# CATÁLOGOS DE SERVIÇOS
# ============================================================================

@admin.register(TipoServico)
class TipoServicoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'descricao', 'data_cadastro']
    search_fields = ['nome', 'descricao']
    readonly_fields = ['data_cadastro']
    list_per_page = 25


class ServicoRecursoInline(admin.TabularInline):
    model = ServicoRecurso
    extra = 1
    autocomplete_fields = ['recurso']


class ServicoProdutoInline(admin.TabularInline):
    model = ServicoProduto
    extra = 1
    autocomplete_fields = ['produto']


class ServicoEPIInline(admin.TabularInline):
    model = ServicoEPI
    extra = 1
    autocomplete_fields = ['epi']


@admin.register(Servico)
class ServicoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'tipo_servico', 'descricao', 'data_cadastro']
    list_filter = ['tipo_servico', 'data_cadastro']
    search_fields = ['nome', 'descricao']
    autocomplete_fields = ['tipo_servico']
    readonly_fields = ['data_cadastro']
    inlines = [ServicoRecursoInline, ServicoProdutoInline, ServicoEPIInline]
    list_per_page = 25


# ============================================================================
# RECURSOS
# ============================================================================

@admin.register(TipoRecurso)
class TipoRecursoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'descricao', 'data_cadastro']
    search_fields = ['nome', 'descricao']
    readonly_fields = ['data_cadastro']
    list_per_page = 25


@admin.register(Recurso)
class RecursoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'tipo_recurso', 'descricao', 'data_cadastro']
    list_filter = ['tipo_recurso', 'data_cadastro']
    search_fields = ['nome', 'descricao']
    autocomplete_fields = ['tipo_recurso']
    readonly_fields = ['data_cadastro']
    list_per_page = 25


# ============================================================================
# PRODUTOS
# ============================================================================

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'unidade_medida', 'descricao', 'data_cadastro']
    search_fields = ['nome', 'descricao']
    readonly_fields = ['data_cadastro']
    list_per_page = 25


# ============================================================================
# EPIs
# ============================================================================

@admin.register(TipoEPI)
class TipoEPIAdmin(admin.ModelAdmin):
    list_display = ['nome', 'descricao', 'data_cadastro']
    search_fields = ['nome', 'descricao']
    readonly_fields = ['data_cadastro']
    list_per_page = 25


@admin.register(EPI)
class EPIAdmin(admin.ModelAdmin):
    list_display = ['nome', 'tipo_epi', 'descricao', 'data_cadastro']
    list_filter = ['tipo_epi', 'data_cadastro']
    search_fields = ['nome', 'descricao']
    autocomplete_fields = ['tipo_epi']
    readonly_fields = ['data_cadastro']
    list_per_page = 25


# ============================================================================
# ASSOCIAÇÕES
# ============================================================================

@admin.register(ServicoRecurso)
class ServicoRecursoAdmin(admin.ModelAdmin):
    list_display = ['servico', 'recurso', 'quantidade', 'data_cadastro']
    list_filter = ['servico__tipo_servico', 'recurso__tipo_recurso']
    search_fields = ['servico__nome', 'recurso__nome']
    autocomplete_fields = ['servico', 'recurso']
    readonly_fields = ['data_cadastro']
    list_per_page = 25


@admin.register(ServicoProduto)
class ServicoProdutoAdmin(admin.ModelAdmin):
    list_display = ['servico', 'produto', 'quantidade', 'data_cadastro']
    list_filter = ['servico__tipo_servico']
    search_fields = ['servico__nome', 'produto__nome']
    autocomplete_fields = ['servico', 'produto']
    readonly_fields = ['data_cadastro']
    list_per_page = 25


@admin.register(ServicoEPI)
class ServicoEPIAdmin(admin.ModelAdmin):
    list_display = ['servico', 'epi', 'quantidade', 'data_cadastro']
    list_filter = ['servico__tipo_servico', 'epi__tipo_epi']
    search_fields = ['servico__nome', 'epi__nome']
    autocomplete_fields = ['servico', 'epi']
    readonly_fields = ['data_cadastro']
    list_per_page = 25


# ============================================================================
# HIERARQUIA FÍSICA - LOCAIS
# ============================================================================

@admin.register(Area)
class AreaAdmin(admin.ModelAdmin):
    list_display = ['nome', 'descricao', 'data_cadastro']
    search_fields = ['nome', 'descricao']
    readonly_fields = ['data_cadastro']
    list_per_page = 25


@admin.register(Talhao)
class TalhaoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'area', 'descricao', 'data_cadastro']
    list_filter = ['area', 'data_cadastro']
    search_fields = ['nome', 'descricao', 'area__nome']
    autocomplete_fields = ['area']
    readonly_fields = ['data_cadastro']
    list_per_page = 25


# ============================================================================
# HIERARQUIA ORGANIZACIONAL - SETORES
# ============================================================================

@admin.register(SuperSetor)
class SuperSetorAdmin(admin.ModelAdmin):
    list_display = ['nome', 'descricao', 'data_cadastro']
    search_fields = ['nome', 'descricao']
    readonly_fields = ['data_cadastro']
    list_per_page = 25


@admin.register(Setor)
class SetorAdmin(admin.ModelAdmin):
    list_display = ['nome', 'super_setor', 'descricao', 'data_cadastro']
    list_filter = ['super_setor', 'data_cadastro']
    search_fields = ['nome', 'descricao', 'super_setor__nome']
    autocomplete_fields = ['super_setor']
    readonly_fields = ['data_cadastro']
    list_per_page = 25


@admin.register(SubSetor)
class SubSetorAdmin(admin.ModelAdmin):
    list_display = ['nome', 'setor', 'get_super_setor', 'descricao', 'data_cadastro']
    list_filter = ['setor__super_setor', 'setor', 'data_cadastro']
    search_fields = ['nome', 'descricao', 'setor__nome', 'setor__super_setor__nome']
    autocomplete_fields = ['setor']
    readonly_fields = ['data_cadastro']
    list_per_page = 25
    
    def get_super_setor(self, obj):
        return obj.setor.super_setor.nome
    get_super_setor.short_description = 'Super-Setor'


# ============================================================================
# PRODUÇÃO E ETAPAS
# ============================================================================

class EtapaProducaoInline(admin.TabularInline):
    model = EtapaProducao
    extra = 1
    show_change_link = True


@admin.register(Producao)
class ProducaoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'data_inicio', 'data_fim', 'descricao', 'data_cadastro']
    list_filter = ['data_inicio', 'data_fim', 'data_cadastro']
    search_fields = ['nome', 'descricao']
    readonly_fields = ['data_cadastro']
    inlines = [EtapaProducaoInline]
    list_per_page = 25
    date_hierarchy = 'data_inicio'


class EtapaServicoInline(admin.TabularInline):
    model = EtapaServico
    extra = 1
    autocomplete_fields = ['servico']


@admin.register(EtapaProducao)
class EtapaProducaoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'producao', 'ordem', 'descricao', 'data_cadastro']
    list_filter = ['producao', 'data_cadastro']
    search_fields = ['nome', 'descricao', 'producao__nome']
    autocomplete_fields = ['producao']
    readonly_fields = ['data_cadastro']
    inlines = [EtapaServicoInline]
    list_per_page = 25


@admin.register(EtapaServico)
class EtapaServicoAdmin(admin.ModelAdmin):
    list_display = ['etapa', 'servico', 'ordem', 'data_cadastro']
    list_filter = ['etapa__producao', 'servico__tipo_servico']
    search_fields = ['etapa__nome', 'servico__nome']
    autocomplete_fields = ['etapa', 'servico']
    readonly_fields = ['data_cadastro']
    list_per_page = 25


# ============================================================================
# ORDEM DE SERVIÇO
# ============================================================================

class OSServicoInline(admin.TabularInline):
    model = OSServico
    extra = 1
    autocomplete_fields = ['servico']
    show_change_link = True


class OSRecursoInline(admin.TabularInline):
    model = OSRecurso
    extra = 1
    autocomplete_fields = ['recurso']


class AndamentoInline(admin.TabularInline):
    model = Andamento
    extra = 0
    readonly_fields = ['data_cadastro']
    can_delete = False
    show_change_link = True


@admin.register(OrdemServico)
class OrdemServicoAdmin(admin.ModelAdmin):
    list_display = ['numero', 'producao', 'talhao', 'solicitante', 'status_badge', 'data_prevista', 'data_cadastro']
    list_filter = ['producao', 'talhao__area', 'solicitante', 'data_cadastro', 'data_prevista']
    search_fields = ['numero', 'descricao', 'producao__nome', 'talhao__nome']
    autocomplete_fields = ['producao', 'talhao', 'solicitante']
    readonly_fields = ['data_cadastro']
    inlines = [OSServicoInline, OSRecursoInline, AndamentoInline]
    list_per_page = 25
    date_hierarchy = 'data_cadastro'
    
    def status_badge(self, obj):
        status_atual = obj.get_status_atual()
        if status_atual:
            colors = {
                'aguardando': '#ffc107',
                'em_execucao': '#17a2b8',
                'pausada': '#fd7e14',
                'concluida': '#28a745',
                'cancelada': '#dc3545',
            }
            color = colors.get(status_atual.status, '#6c757d')
            return format_html(
                '<span style="background-color: {}; color: white; padding: 3px 10px; border-radius: 3px; font-weight: bold;">{}</span>',
                color,
                status_atual.get_status_display()
            )
        return format_html('<span style="color: #6c757d;">Sem status</span>')
    status_badge.short_description = 'Status Atual'


class OSServicoPessoaInline(admin.TabularInline):
    model = OSServicoPessoa
    extra = 1
    autocomplete_fields = ['pessoa']


@admin.register(OSServico)
class OSServicoAdmin(admin.ModelAdmin):
    list_display = ['ordem_servico', 'servico', 'data_prevista', 'data_cadastro']
    list_filter = ['ordem_servico__producao', 'servico__tipo_servico', 'data_cadastro']
    search_fields = ['ordem_servico__numero', 'servico__nome', 'observacoes']
    autocomplete_fields = ['ordem_servico', 'servico']
    readonly_fields = ['data_cadastro']
    inlines = [OSServicoPessoaInline]
    list_per_page = 25


@admin.register(OSServicoPessoa)
class OSServicoPessoaAdmin(admin.ModelAdmin):
    list_display = ['os_servico', 'pessoa', 'data_cadastro']
    list_filter = ['os_servico__ordem_servico__producao', 'pessoa']
    search_fields = ['os_servico__ordem_servico__numero', 'os_servico__servico__nome', 'pessoa__username', 'pessoa__first_name', 'pessoa__last_name']
    autocomplete_fields = ['os_servico', 'pessoa']
    readonly_fields = ['data_cadastro']
    list_per_page = 25


@admin.register(OSRecurso)
class OSRecursoAdmin(admin.ModelAdmin):
    list_display = ['ordem_servico', 'recurso', 'quantidade', 'data_cadastro']
    list_filter = ['ordem_servico__producao', 'recurso__tipo_recurso']
    search_fields = ['ordem_servico__numero', 'recurso__nome']
    autocomplete_fields = ['ordem_servico', 'recurso']
    readonly_fields = ['data_cadastro']
    list_per_page = 25


# ============================================================================
# ANDAMENTO E RASTREAMENTO
# ============================================================================

class AndamentoPessoaInline(admin.TabularInline):
    model = AndamentoPessoa
    extra = 1
    autocomplete_fields = ['pessoa']


class TempoInline(admin.TabularInline):
    model = Tempo
    extra = 0
    readonly_fields = ['data_hora']
    can_delete = False


@admin.register(Andamento)
class AndamentoAdmin(admin.ModelAdmin):
    list_display = ['ordem_servico', 'status_badge', 'observacoes_truncadas', 'data_cadastro']
    list_filter = ['status', 'ordem_servico__producao', 'data_cadastro']
    search_fields = ['ordem_servico__numero', 'observacoes']
    autocomplete_fields = ['ordem_servico']
    readonly_fields = ['data_cadastro']
    inlines = [AndamentoPessoaInline, TempoInline]
    list_per_page = 25
    date_hierarchy = 'data_cadastro'
    
    def status_badge(self, obj):
        colors = {
            'aguardando': '#ffc107',
            'em_execucao': '#17a2b8',
            'pausada': '#fd7e14',
            'concluida': '#28a745',
            'cancelada': '#dc3545',
        }
        color = colors.get(obj.status, '#6c757d')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 10px; border-radius: 3px; font-weight: bold;">{}</span>',
            color,
            obj.get_status_display()
        )
    status_badge.short_description = 'Status'
    
    def observacoes_truncadas(self, obj):
        if obj.observacoes:
            return obj.observacoes[:50] + '...' if len(obj.observacoes) > 50 else obj.observacoes
        return '-'
    observacoes_truncadas.short_description = 'Observações'


@admin.register(AndamentoPessoa)
class AndamentoPessoaAdmin(admin.ModelAdmin):
    list_display = ['andamento', 'pessoa', 'data_cadastro']
    list_filter = ['andamento__status', 'pessoa']
    search_fields = ['andamento__ordem_servico__numero', 'pessoa__username', 'pessoa__first_name', 'pessoa__last_name']
    autocomplete_fields = ['andamento', 'pessoa']
    readonly_fields = ['data_cadastro']
    list_per_page = 25


@admin.register(Tempo)
class TempoAdmin(admin.ModelAdmin):
    list_display = ['andamento', 'tipo_badge', 'data_hora', 'observacoes_truncadas']
    list_filter = ['tipo', 'data_hora', 'andamento__status']
    search_fields = ['andamento__ordem_servico__numero', 'observacoes']
    autocomplete_fields = ['andamento']
    readonly_fields = ['data_hora']
    list_per_page = 25
    date_hierarchy = 'data_hora'
    
    def tipo_badge(self, obj):
        colors = {
            'inicio': '#28a745',
            'pausa': '#ffc107',
            'retomada': '#17a2b8',
            'fim': '#6c757d',
        }
        color = colors.get(obj.tipo, '#6c757d')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 10px; border-radius: 3px; font-weight: bold;">{}</span>',
            color,
            obj.get_tipo_display()
        )
    tipo_badge.short_description = 'Tipo'
    
    def observacoes_truncadas(self, obj):
        if obj.observacoes:
            return obj.observacoes[:50] + '...' if len(obj.observacoes) > 50 else obj.observacoes
        return '-'
    observacoes_truncadas.short_description = 'Observações'


# Customização do título do Admin
admin.site.site_header = 'Sistema Solicita - Administração'
admin.site.site_title = 'Sistema Solicita'
admin.site.index_title = 'Gerenciamento de Ordens de Serviço'
