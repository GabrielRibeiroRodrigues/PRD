"""
Testes do Sistema Solicita
"""
from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from datetime import date

from .models import (
    TipoServico, Servico, Area, Talhao, Producao, OrdemServico,
    Andamento, Tempo, TipoRecurso, Recurso
)


class TipoServicoModelTest(TestCase):
    """Testes do modelo TipoServico"""
    
    def test_criar_tipo_servico(self):
        """Teste criação de tipo de serviço"""
        tipo = TipoServico.objects.create(
            nome="Manutenção",
            descricao="Serviços de manutenção"
        )
        self.assertEqual(tipo.nome, "Manutenção")
        self.assertIsNotNone(tipo.data_cadastro)
    
    def test_unicidade_nome(self):
        """Teste unicidade do nome"""
        TipoServico.objects.create(nome="Manutenção")
        with self.assertRaises(Exception):
            TipoServico.objects.create(nome="Manutenção")


class ServicoModelTest(TestCase):
    """Testes do modelo Servico"""
    
    def setUp(self):
        self.tipo = TipoServico.objects.create(nome="Manutenção")
    
    def test_criar_servico(self):
        """Teste criação de serviço"""
        servico = Servico.objects.create(
            nome="Troca de óleo",
            tipo_servico=self.tipo
        )
        self.assertEqual(servico.nome, "Troca de óleo")
        self.assertEqual(servico.tipo_servico, self.tipo)
    
    def test_delete_protection(self):
        """Teste proteção de exclusão"""
        servico = Servico.objects.create(
            nome="Troca de óleo",
            tipo_servico=self.tipo
        )
        # Não deve permitir excluir tipo que tem serviços
        with self.assertRaises(Exception):
            self.tipo.delete()


class OrdemServicoModelTest(TestCase):
    """Testes do modelo OrdemServico"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='teste',
            password='senha123'
        )
        self.area = Area.objects.create(nome="Área 1")
        self.talhao = Talhao.objects.create(
            nome="Talhão A",
            area=self.area
        )
        self.producao = Producao.objects.create(nome="Produção 2024")
    
    def test_criar_ordem_servico(self):
        """Teste criação de ordem de serviço"""
        os = OrdemServico.objects.create(
            numero="OS-001",
            producao=self.producao,
            talhao=self.talhao,
            solicitante=self.user,
            data_prevista=date.today()
        )
        self.assertEqual(os.numero, "OS-001")
        self.assertEqual(os.producao, self.producao)
        self.assertIsNotNone(os.data_cadastro)
    
    def test_unicidade_numero(self):
        """Teste unicidade do número da OS"""
        OrdemServico.objects.create(
            numero="OS-001",
            producao=self.producao,
            talhao=self.talhao,
            solicitante=self.user
        )
        with self.assertRaises(Exception):
            OrdemServico.objects.create(
                numero="OS-001",
                producao=self.producao,
                talhao=self.talhao,
                solicitante=self.user
            )


class AndamentoModelTest(TestCase):
    """Testes do modelo Andamento e transições de status"""
    
    def setUp(self):
        self.user = User.objects.create_user(username='teste', password='senha123')
        self.area = Area.objects.create(nome="Área 1")
        self.talhao = Talhao.objects.create(nome="Talhão A", area=self.area)
        self.producao = Producao.objects.create(nome="Produção 2024")
        self.os = OrdemServico.objects.create(
            numero="OS-001",
            producao=self.producao,
            talhao=self.talhao,
            solicitante=self.user
        )
    
    def test_criar_andamento_inicial(self):
        """Teste criação de andamento inicial"""
        andamento = Andamento.objects.create(
            ordem_servico=self.os,
            status='aguardando'
        )
        self.assertEqual(andamento.status, 'aguardando')
    
    def test_transicao_valida(self):
        """Teste transição válida de status"""
        # Criar andamento inicial
        Andamento.objects.create(
            ordem_servico=self.os,
            status='aguardando'
        )
        
        # Transição válida: aguardando -> em_execucao
        andamento2 = Andamento(
            ordem_servico=self.os,
            status='em_execucao'
        )
        # Não deve lançar exceção
        try:
            andamento2.full_clean()
            andamento2.save()
            self.assertTrue(True)
        except ValidationError:
            self.fail("Transição válida não deveria lançar exceção")
    
    def test_transicao_invalida(self):
        """Teste transição inválida de status"""
        # Criar andamento inicial
        Andamento.objects.create(
            ordem_servico=self.os,
            status='aguardando'
        )
        
        # Transição inválida: aguardando -> concluida
        andamento2 = Andamento(
            ordem_servico=self.os,
            status='concluida'
        )
        
        with self.assertRaises(ValidationError):
            andamento2.full_clean()


class TempoModelTest(TestCase):
    """Testes do modelo Tempo e sequência de eventos"""
    
    def setUp(self):
        self.user = User.objects.create_user(username='teste', password='senha123')
        self.area = Area.objects.create(nome="Área 1")
        self.talhao = Talhao.objects.create(nome="Talhão A", area=self.area)
        self.producao = Producao.objects.create(nome="Produção 2024")
        self.os = OrdemServico.objects.create(
            numero="OS-001",
            producao=self.producao,
            talhao=self.talhao,
            solicitante=self.user
        )
        self.andamento = Andamento.objects.create(
            ordem_servico=self.os,
            status='em_execucao'
        )
    
    def test_primeiro_evento_deve_ser_inicio(self):
        """Teste que primeiro evento deve ser 'inicio'"""
        tempo = Tempo(
            andamento=self.andamento,
            tipo='pausa'  # Inválido como primeiro evento
        )
        
        with self.assertRaises(ValidationError):
            tempo.full_clean()
    
    def test_sequencia_valida_inicio_pausa(self):
        """Teste sequência válida: inicio -> pausa"""
        # Criar evento de início
        Tempo.objects.create(
            andamento=self.andamento,
            tipo='inicio'
        )
        
        # Sequência válida: pausa após início
        tempo2 = Tempo(
            andamento=self.andamento,
            tipo='pausa'
        )
        
        try:
            tempo2.full_clean()
            tempo2.save()
            self.assertTrue(True)
        except ValidationError:
            self.fail("Sequência válida não deveria lançar exceção")
    
    def test_sequencia_invalida(self):
        """Teste sequência inválida de eventos"""
        # Criar evento de início
        Tempo.objects.create(
            andamento=self.andamento,
            tipo='inicio'
        )
        
        # Sequência inválida: retomada após início
        tempo2 = Tempo(
            andamento=self.andamento,
            tipo='retomada'
        )
        
        with self.assertRaises(ValidationError):
            tempo2.full_clean()


class ViewsTest(TestCase):
    """Testes de views"""
    
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='teste',
            password='senha123'
        )
        self.client.login(username='teste', password='senha123')
        
        self.area = Area.objects.create(nome="Área 1")
        self.talhao = Talhao.objects.create(nome="Talhão A", area=self.area)
        self.producao = Producao.objects.create(nome="Produção 2024")
    
    def test_index_view(self):
        """Teste view index"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Dashboard')
    
    def test_ordemservico_list_view(self):
        """Teste view lista de OS"""
        response = self.client.get('/ordens/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Ordens de Serviço')
    
    def test_ordemservico_create_view(self):
        """Teste view criar OS"""
        response = self.client.get('/ordens/nova/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Nova Ordem de Serviço')
    
    def test_criar_os_post(self):
        """Teste criar OS via POST"""
        data = {
            'numero': 'OS-TEST-001',
            'producao': self.producao.id,
            'talhao': self.talhao.id,
            'descricao': 'Teste de criação'
        }
        response = self.client.post('/ordens/nova/', data)
        
        # Deve redirecionar após sucesso
        self.assertEqual(response.status_code, 302)
        
        # Verificar se foi criada
        self.assertTrue(OrdemServico.objects.filter(numero='OS-TEST-001').exists())


class IntegrationTest(TestCase):
    """Testes de integração"""
    
    def setUp(self):
        # Criar estrutura completa
        self.user = User.objects.create_user(username='teste', password='senha123')
        self.area = Area.objects.create(nome="Área Norte")
        self.talhao = Talhao.objects.create(nome="Talhão 01", area=self.area)
        self.producao = Producao.objects.create(nome="Safra 2024")
        
        self.tipo_servico = TipoServico.objects.create(nome="Manutenção")
        self.servico = Servico.objects.create(
            nome="Revisão",
            tipo_servico=self.tipo_servico
        )
        
        self.tipo_recurso = TipoRecurso.objects.create(nome="Veículo")
        self.recurso = Recurso.objects.create(
            nome="Trator",
            tipo_recurso=self.tipo_recurso
        )
    
    def test_fluxo_completo_os(self):
        """Teste fluxo completo: criar OS -> alterar status -> registrar tempo"""
        
        # 1. Criar OS
        os = OrdemServico.objects.create(
            numero="OS-INT-001",
            producao=self.producao,
            talhao=self.talhao,
            solicitante=self.user
        )
        self.assertIsNotNone(os.pk)
        
        # 2. Criar andamento inicial
        andamento1 = Andamento.objects.create(
            ordem_servico=os,
            status='aguardando'
        )
        self.assertEqual(andamento1.status, 'aguardando')
        
        # 3. Alterar para em execução
        andamento2 = Andamento.objects.create(
            ordem_servico=os,
            status='em_execucao'
        )
        self.assertEqual(andamento2.status, 'em_execucao')
        
        # 4. Registrar tempo de início
        tempo1 = Tempo.objects.create(
            andamento=andamento2,
            tipo='inicio'
        )
        self.assertEqual(tempo1.tipo, 'inicio')
        
        # 5. Registrar pausa
        tempo2 = Tempo.objects.create(
            andamento=andamento2,
            tipo='pausa'
        )
        self.assertEqual(tempo2.tipo, 'pausa')
        
        # 6. Verificar histórico
        self.assertEqual(os.andamentos.count(), 2)
        self.assertEqual(andamento2.tempos.count(), 2)
        
        # 7. Verificar status atual
        status_atual = os.get_status_atual()
        self.assertEqual(status_atual.status, 'em_execucao')
