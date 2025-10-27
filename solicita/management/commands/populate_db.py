"""
Comando para popular o banco de dados com dados fictícios de teste
Uso: python manage.py populate_db
"""
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.db import transaction
from datetime import date, timedelta
import random

from solicita.models import (
    TipoServico, Servico, TipoRecurso, Recurso, Produto, TipoEPI, EPI,
    ServicoRecurso, ServicoProduto, ServicoEPI,
    Area, Talhao, SuperSetor, Setor, SubSetor,
    Producao, EtapaProducao, EtapaServico,
    OrdemServico, OSServico, OSServicoPessoa, OSRecurso,
    Andamento, AndamentoPessoa, Tempo
)


class Command(BaseCommand):
    help = 'Popula o banco de dados com dados fictícios de teste'

    def add_arguments(self, parser):
        parser.add_argument(
            '--clear',
            action='store_true',
            help='Limpa todos os dados antes de popular',
        )

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Iniciando população do banco...'))

        if options['clear']:
            self.stdout.write(self.style.WARNING('Limpando dados existentes...'))
            self.clear_data()

        try:
            with transaction.atomic():
                # 1. Criar usuários
                self.stdout.write('Criando usuários...')
                users = self.create_users()

                # 2. Criar estrutura física
                self.stdout.write('Criando áreas e talhões...')
                areas, talhoes = self.create_areas_talhoes()

                # 3. Criar estrutura organizacional
                self.stdout.write('Criando setores...')
                setores = self.create_setores()

                # 4. Criar catálogo de serviços
                self.stdout.write('Criando tipos e serviços...')
                servicos = self.create_servicos()

                # 5. Criar recursos
                self.stdout.write('Criando recursos...')
                recursos = self.create_recursos()

                # 6. Criar produtos
                self.stdout.write('Criando produtos...')
                produtos = self.create_produtos()

                # 7. Criar EPIs
                self.stdout.write('Criando EPIs...')
                epis = self.create_epis()

                # 8. Criar associações
                self.stdout.write('Criando associações...')
                self.create_associacoes(servicos, recursos, produtos, epis)

                # 9. Criar produções
                self.stdout.write('Criando produções e etapas...')
                producoes = self.create_producoes(servicos)

                # 10. Criar ordens de serviço
                self.stdout.write('Criando ordens de serviço...')
                ordens = self.create_ordens_servico(users, producoes, talhoes, servicos, recursos)

                # 11. Criar andamentos
                self.stdout.write('Criando andamentos...')
                self.create_andamentos(ordens, users)

            self.stdout.write(self.style.SUCCESS('✅ Banco populado com sucesso!'))
            self.print_summary()

        except Exception as e:
            self.stdout.write(self.style.ERROR(f'❌ Erro: {str(e)}'))
            raise

    def clear_data(self):
        """Limpa todos os dados"""
        models = [
            Tempo, AndamentoPessoa, Andamento,
            OSRecurso, OSServicoPessoa, OSServico, OrdemServico,
            EtapaServico, EtapaProducao, Producao,
            ServicoEPI, ServicoProduto, ServicoRecurso,
            SubSetor, Setor, SuperSetor,
            Talhao, Area,
            EPI, TipoEPI, Produto, Recurso, TipoRecurso,
            Servico, TipoServico,
        ]
        for model in models:
            model.objects.all().delete()
        User.objects.exclude(is_superuser=True).delete()

    def create_users(self):
        """Cria usuários de teste"""
        users = []
        
        # Coordenadores
        for i in range(1, 4):
            user, created = User.objects.get_or_create(
                username=f'coordenador{i}',
                defaults={
                    'first_name': f'Coordenador',
                    'last_name': f'{i}',
                    'email': f'coordenador{i}@exemplo.com',
                }
            )
            if created:
                user.set_password('senha123')
                user.save()
            users.append(user)

        # Técnicos
        for i in range(1, 6):
            user, created = User.objects.get_or_create(
                username=f'tecnico{i}',
                defaults={
                    'first_name': f'Técnico',
                    'last_name': f'{i}',
                    'email': f'tecnico{i}@exemplo.com',
                }
            )
            if created:
                user.set_password('senha123')
                user.save()
            users.append(user)

        return users

    def create_areas_talhoes(self):
        """Cria áreas e talhões"""
        areas = []
        talhoes = []

        area_names = ['Área Norte', 'Área Sul', 'Área Leste', 'Área Oeste', 'Área Central']
        
        for area_name in area_names:
            area, _ = Area.objects.get_or_create(
                nome=area_name,
                defaults={'descricao': f'Descrição da {area_name}'}
            )
            areas.append(area)

            # Criar talhões para cada área
            for i in range(1, 6):
                talhao, _ = Talhao.objects.get_or_create(
                    nome=f'Talhão {i}',
                    area=area,
                    defaults={'descricao': f'Talhão {i} da {area_name}'}
                )
                talhoes.append(talhao)

        return areas, talhoes

    def create_setores(self):
        """Cria hierarquia organizacional"""
        setores = []

        # Super-setores
        super_setores_data = [
            'Operações',
            'Logística',
            'Manutenção',
            'Qualidade'
        ]

        for ss_name in super_setores_data:
            super_setor, _ = SuperSetor.objects.get_or_create(
                nome=ss_name,
                defaults={'descricao': f'Super-setor de {ss_name}'}
            )

            # Criar setores
            for i in range(1, 4):
                setor, _ = Setor.objects.get_or_create(
                    nome=f'Setor {i}',
                    super_setor=super_setor,
                    defaults={'descricao': f'Setor {i} de {ss_name}'}
                )
                setores.append(setor)

                # Criar sub-setores
                for j in range(1, 3):
                    SubSetor.objects.get_or_create(
                        nome=f'Sub-setor {j}',
                        setor=setor,
                        defaults={'descricao': f'Sub-setor {j} do Setor {i}'}
                    )

        return setores

    def create_servicos(self):
        """Cria tipos de serviço e serviços"""
        servicos = []

        tipos_servicos = {
            'Manutenção': ['Troca de óleo', 'Revisão geral', 'Calibragem', 'Limpeza de filtros'],
            'Limpeza': ['Limpeza de área', 'Desinfecção', 'Organização'],
            'Instalação': ['Instalação elétrica', 'Instalação hidráulica', 'Montagem'],
            'Colheita': ['Colheita manual', 'Colheita mecanizada', 'Seleção'],
            'Plantio': ['Preparo de solo', 'Plantio', 'Adubação'],
        }

        for tipo_nome, servicos_lista in tipos_servicos.items():
            tipo, _ = TipoServico.objects.get_or_create(
                nome=tipo_nome,
                defaults={'descricao': f'Serviços de {tipo_nome}'}
            )

            for servico_nome in servicos_lista:
                servico, _ = Servico.objects.get_or_create(
                    nome=servico_nome,
                    defaults={
                        'tipo_servico': tipo,
                        'descricao': f'Serviço de {servico_nome}'
                    }
                )
                servicos.append(servico)

        return servicos

    def create_recursos(self):
        """Cria tipos de recurso e recursos"""
        recursos = []

        tipos_recursos = {
            'Veículo': ['Trator John Deere', 'Caminhão Ford', 'Pickup Toyota', 'Van Fiat'],
            'Ferramenta': ['Chave inglesa', 'Martelo', 'Furadeira', 'Serra elétrica'],
            'Equipamento': ['Gerador', 'Compressor', 'Solda', 'Empilhadeira'],
        }

        for tipo_nome, recursos_lista in tipos_recursos.items():
            tipo, _ = TipoRecurso.objects.get_or_create(
                nome=tipo_nome,
                defaults={'descricao': f'Tipo {tipo_nome}'}
            )

            for recurso_nome in recursos_lista:
                recurso, _ = Recurso.objects.get_or_create(
                    nome=recurso_nome,
                    defaults={
                        'tipo_recurso': tipo,
                        'descricao': f'Recurso {recurso_nome}'
                    }
                )
                recursos.append(recurso)

        return recursos

    def create_produtos(self):
        """Cria produtos"""
        produtos = []

        produtos_lista = [
            ('Óleo lubrificante 15W40', 'Litro'),
            ('Filtro de óleo', 'Unidade'),
            ('Filtro de ar', 'Unidade'),
            ('Graxa', 'Kg'),
            ('Adubo NPK', 'Saco 50kg'),
            ('Sementes', 'Kg'),
            ('Defensivo agrícola', 'Litro'),
        ]

        for nome, unidade in produtos_lista:
            produto, _ = Produto.objects.get_or_create(
                nome=nome,
                defaults={
                    'descricao': f'Produto {nome}',
                    'unidade_medida': unidade
                }
            )
            produtos.append(produto)

        return produtos

    def create_epis(self):
        """Cria tipos de EPI e EPIs"""
        epis = []

        tipos_epis = {
            'Proteção da Cabeça': ['Capacete', 'Boné árabe'],
            'Proteção dos Olhos': ['Óculos de segurança', 'Protetor facial'],
            'Proteção das Mãos': ['Luvas de couro', 'Luvas de borracha'],
            'Proteção dos Pés': ['Botina de segurança', 'Bota de borracha'],
            'Proteção do Corpo': ['Macacão', 'Colete refletivo'],
        }

        for tipo_nome, epis_lista in tipos_epis.items():
            tipo, _ = TipoEPI.objects.get_or_create(
                nome=tipo_nome,
                defaults={'descricao': f'EPIs para {tipo_nome}'}
            )

            for epi_nome in epis_lista:
                epi, _ = EPI.objects.get_or_create(
                    nome=epi_nome,
                    defaults={
                        'tipo_epi': tipo,
                        'descricao': f'EPI {epi_nome}'
                    }
                )
                epis.append(epi)

        return epis

    def create_associacoes(self, servicos, recursos, produtos, epis):
        """Cria associações entre serviços, recursos, produtos e EPIs"""
        # Associar alguns recursos aos serviços
        for servico in servicos[:10]:
            for recurso in random.sample(recursos, min(2, len(recursos))):
                ServicoRecurso.objects.get_or_create(
                    servico=servico,
                    recurso=recurso,
                    defaults={'quantidade': random.randint(1, 5)}
                )

        # Associar alguns produtos aos serviços
        for servico in servicos[:10]:
            for produto in random.sample(produtos, min(2, len(produtos))):
                ServicoProduto.objects.get_or_create(
                    servico=servico,
                    produto=produto,
                    defaults={'quantidade': random.randint(1, 10)}
                )

        # Associar alguns EPIs aos serviços
        for servico in servicos:
            for epi in random.sample(epis, min(3, len(epis))):
                ServicoEPI.objects.get_or_create(
                    servico=servico,
                    epi=epi,
                    defaults={'quantidade': random.randint(1, 2)}
                )

    def create_producoes(self, servicos):
        """Cria produções e etapas"""
        producoes = []

        producoes_data = [
            ('Safra 2024', 'Produção da safra 2024'),
            ('Manutenção Preventiva Q1', 'Manutenção do primeiro trimestre'),
            ('Projeto Expansão Norte', 'Expansão da área norte'),
        ]

        for nome, descricao in producoes_data:
            producao, _ = Producao.objects.get_or_create(
                nome=nome,
                defaults={
                    'descricao': descricao,
                    'data_inicio': date.today() - timedelta(days=30),
                    'data_fim': date.today() + timedelta(days=90)
                }
            )
            producoes.append(producao)

            # Criar etapas
            etapas_nomes = ['Preparação', 'Execução', 'Finalização']
            for i, etapa_nome in enumerate(etapas_nomes, 1):
                etapa, _ = EtapaProducao.objects.get_or_create(
                    nome=etapa_nome,
                    producao=producao,
                    defaults={
                        'descricao': f'Etapa de {etapa_nome}',
                        'ordem': i
                    }
                )

                # Associar serviços à etapa
                for servico in random.sample(servicos, min(3, len(servicos))):
                    EtapaServico.objects.get_or_create(
                        etapa=etapa,
                        servico=servico,
                        defaults={'ordem': random.randint(1, 10)}
                    )

        return producoes

    def create_ordens_servico(self, users, producoes, talhoes, servicos, recursos):
        """Cria ordens de serviço"""
        ordens = []

        for i in range(1, 21):  # 20 ordens
            producao = random.choice(producoes)
            talhao = random.choice(talhoes)
            solicitante = random.choice(users[:3])  # Coordenadores

            ordem, _ = OrdemServico.objects.get_or_create(
                numero=f'OS-2024-{i:03d}',
                defaults={
                    'descricao': f'Ordem de serviço {i} - Descrição detalhada',
                    'producao': producao,
                    'talhao': talhao,
                    'solicitante': solicitante,
                    'data_prevista': date.today() + timedelta(days=random.randint(1, 30))
                }
            )
            ordens.append(ordem)

            # Adicionar serviços à OS
            for servico in random.sample(servicos, min(3, len(servicos))):
                os_servico, _ = OSServico.objects.get_or_create(
                    ordem_servico=ordem,
                    servico=servico,
                    defaults={
                        'data_prevista': ordem.data_prevista,
                        'observacoes': 'Serviço a ser executado'
                    }
                )

                # Atribuir pessoas ao serviço
                for pessoa in random.sample(users[3:], min(2, len(users[3:]))):  # Técnicos
                    OSServicoPessoa.objects.get_or_create(
                        os_servico=os_servico,
                        pessoa=pessoa
                    )

            # Adicionar recursos à OS
            for recurso in random.sample(recursos, min(2, len(recursos))):
                OSRecurso.objects.get_or_create(
                    ordem_servico=ordem,
                    recurso=recurso,
                    defaults={'quantidade': random.randint(1, 3)}
                )

        return ordens

    def create_andamentos(self, ordens, users):
        """Cria andamentos e tempos para as ordens"""
        status_choices = ['aguardando', 'em_execucao', 'pausada', 'concluida', 'cancelada']

        for i, ordem in enumerate(ordens):
            # Definir quantos andamentos criar (1 a 4)
            num_andamentos = random.randint(1, 4)
            
            # Primeiro andamento sempre é "aguardando"
            andamento1 = Andamento.objects.create(
                ordem_servico=ordem,
                status='aguardando',
                observacoes='OS criada e aguardando início'
            )
            AndamentoPessoa.objects.create(
                andamento=andamento1,
                pessoa=ordem.solicitante
            )

            if num_andamentos > 1:
                # Segundo andamento: em_execucao
                andamento2 = Andamento.objects.create(
                    ordem_servico=ordem,
                    status='em_execucao',
                    observacoes='Início da execução'
                )
                pessoa_exec = random.choice(users[3:])
                AndamentoPessoa.objects.create(
                    andamento=andamento2,
                    pessoa=pessoa_exec
                )

                # Criar tempos
                Tempo.objects.create(
                    andamento=andamento2,
                    tipo='inicio',
                    observacoes='Início dos trabalhos'
                )

                if num_andamentos > 2:
                    # Registrar pausa e retomada
                    Tempo.objects.create(
                        andamento=andamento2,
                        tipo='pausa',
                        observacoes='Pausa para almoço'
                    )
                    Tempo.objects.create(
                        andamento=andamento2,
                        tipo='retomada',
                        observacoes='Retorno do almoço'
                    )

                if num_andamentos > 3:
                    # Finalizar
                    Tempo.objects.create(
                        andamento=andamento2,
                        tipo='fim',
                        observacoes='Fim dos trabalhos'
                    )
                    
                    andamento3 = Andamento.objects.create(
                        ordem_servico=ordem,
                        status='concluida',
                        observacoes='OS concluída com sucesso'
                    )
                    AndamentoPessoa.objects.create(
                        andamento=andamento3,
                        pessoa=pessoa_exec
                    )

    def print_summary(self):
        """Imprime resumo dos dados criados"""
        self.stdout.write('\n' + '='*60)
        self.stdout.write(self.style.SUCCESS('📊 RESUMO DOS DADOS CRIADOS:'))
        self.stdout.write('='*60)
        
        self.stdout.write(f'👥 Usuários: {User.objects.count()}')
        self.stdout.write(f'🏢 Áreas: {Area.objects.count()}')
        self.stdout.write(f'📍 Talhões: {Talhao.objects.count()}')
        self.stdout.write(f'🏛️  Super-Setores: {SuperSetor.objects.count()}')
        self.stdout.write(f'🏛️  Setores: {Setor.objects.count()}')
        self.stdout.write(f'🏛️  Sub-Setores: {SubSetor.objects.count()}')
        self.stdout.write(f'🔧 Tipos de Serviço: {TipoServico.objects.count()}')
        self.stdout.write(f'🔧 Serviços: {Servico.objects.count()}')
        self.stdout.write(f'📦 Tipos de Recurso: {TipoRecurso.objects.count()}')
        self.stdout.write(f'📦 Recursos: {Recurso.objects.count()}')
        self.stdout.write(f'📦 Produtos: {Produto.objects.count()}')
        self.stdout.write(f'🦺 Tipos de EPI: {TipoEPI.objects.count()}')
        self.stdout.write(f'🦺 EPIs: {EPI.objects.count()}')
        self.stdout.write(f'🏭 Produções: {Producao.objects.count()}')
        self.stdout.write(f'📊 Etapas: {EtapaProducao.objects.count()}')
        self.stdout.write(f'📋 Ordens de Serviço: {OrdemServico.objects.count()}')
        self.stdout.write(f'🔄 Andamentos: {Andamento.objects.count()}')
        self.stdout.write(f'⏱️  Tempos: {Tempo.objects.count()}')
        
        self.stdout.write('\n' + '='*60)
        self.stdout.write(self.style.SUCCESS('✅ Dados de teste prontos para uso!'))
        self.stdout.write('='*60 + '\n')
        
        self.stdout.write(self.style.WARNING('👤 Credenciais dos usuários criados:'))
        self.stdout.write('   Coordenadores: coordenador1, coordenador2, coordenador3')
        self.stdout.write('   Técnicos: tecnico1, tecnico2, tecnico3, tecnico4, tecnico5')
        self.stdout.write('   Senha: senha123')
        self.stdout.write('')
