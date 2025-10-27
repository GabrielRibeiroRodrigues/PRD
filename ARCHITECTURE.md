# Arquitetura do Sistema Solicita

## Visão Geral

O Sistema Solicita é uma aplicação web monolítica desenvolvida com Django, seguindo o padrão MTV (Model-Template-View), que implementa todos os requisitos funcionais especificados no PRD (Documento de Requisitos de Produto).

## Stack Tecnológico

### Backend
- **Python 3.8+**: Linguagem de programação
- **Django 4.2.7**: Framework web full-stack
- **Django ORM**: Mapeamento objeto-relacional

### Banco de Dados
- **PostgreSQL 12+**: Sistema de gerenciamento de banco de dados relacional
- Escolhido por sua robustez, integridade referencial e suporte a transações ACID

### Frontend
- **HTML5**: Estrutura das páginas
- **Bootstrap 5**: Framework CSS responsivo
- **Bootstrap Icons**: Biblioteca de ícones
- **JavaScript (Vanilla)**: Interatividade básica

### Infraestrutura
- **python-decouple**: Gestão de configurações sensíveis
- **Pillow**: Processamento de imagens (futuro)

## Arquitetura de Camadas

```
┌─────────────────────────────────────────────┐
│          CAMADA DE APRESENTAÇÃO             │
│  (Templates HTML + Bootstrap + JavaScript)  │
└─────────────────────────────────────────────┘
                     ↓
┌─────────────────────────────────────────────┐
│           CAMADA DE APLICAÇÃO               │
│        (Views + Forms + URLs)               │
└─────────────────────────────────────────────┘
                     ↓
┌─────────────────────────────────────────────┐
│          CAMADA DE NEGÓCIO                  │
│   (Models + Validações + Regras)            │
└─────────────────────────────────────────────┘
                     ↓
┌─────────────────────────────────────────────┐
│          CAMADA DE DADOS                    │
│         (PostgreSQL + ORM)                  │
└─────────────────────────────────────────────┘
```

## Estrutura de Modelos

### 1. Catálogos Base (RF01-RF05, RF18-RF25)

```
TipoServico (1) ──→ (N) Servico
TipoRecurso (1) ──→ (N) Recurso
TipoEPI (1) ──→ (N) EPI
Produto (standalone)
```

### 2. Associações (Many-to-Many)

```
Servico (M) ←─→ (N) Recurso  [ServicoRecurso]
Servico (M) ←─→ (N) Produto  [ServicoProduto]
Servico (M) ←─→ (N) EPI      [ServicoEPI]
```

### 3. Hierarquias (RF16-RF22)

```
SuperSetor (1) ──→ (N) Setor (1) ──→ (N) SubSetor
Area (1) ──→ (N) Talhao
```

### 4. Produção (RF06-RF08)

```
Producao (1) ──→ (N) EtapaProducao
EtapaProducao (M) ←─→ (N) Servico [EtapaServico]
```

### 5. Ordem de Serviço (RF09-RF12)

```
OrdemServico (1) ──→ (N) OSServico
              (1) ──→ (N) OSRecurso
              (1) ──→ (N) Andamento

OSServico (1) ──→ (N) OSServicoPessoa
```

### 6. Rastreamento (RF13-RF15)

```
Andamento (1) ──→ (N) AndamentoPessoa
          (1) ──→ (N) Tempo
```

## Diagrama de Relacionamentos Principais

```
┌──────────────┐        ┌──────────────┐
│   Producao   │1      N│ OrdemServico │
│              │───────→│              │
└──────────────┘        └──────────────┘
                              │1
                              │
                              │N
                        ┌──────────────┐
                        │  Andamento   │
                        │  (Status)    │
                        └──────────────┘
                              │1
                              │
                              │N
                        ┌──────────────┐
                        │    Tempo     │
                        │  (Eventos)   │
                        └──────────────┘
```

## Padrões de Design Implementados

### 1. **Model-Template-View (MTV)**
- **Model**: Lógica de negócio e acesso a dados (`models.py`)
- **Template**: Apresentação HTML (`templates/`)
- **View**: Controle de fluxo (`views.py`)

### 2. **Repository Pattern (implícito no ORM)**
- Django ORM abstrai o acesso ao banco de dados
- Queries complexas encapsuladas nos modelos

### 3. **Form Pattern**
- `forms.py` centraliza validação e renderização de formulários
- Separação entre lógica de apresentação e validação

### 4. **Admin Pattern**
- Django Admin como interface administrativa pronta
- Customizações específicas em `admin.py`

## Regras de Integridade

### 1. **Proteção Referencial**
```python
on_delete=models.PROTECT
```
- Impede exclusão acidental de registros referenciados
- Garante integridade de dados históricos

### 2. **Unicidade**
```python
unique=True
unique_together=['campo1', 'campo2']
```
- Evita duplicação de registros
- Garante combinações únicas

### 3. **Auditoria Automática**
```python
data_cadastro = models.DateTimeField(auto_now_add=True)
```
- Registro automático de timestamps
- Rastreabilidade completa

## Validações de Negócio

### 1. **Transições de Status (Andamento)**

Implementado no método `clean()` do modelo `Andamento`:

```python
def clean(self):
    # Valida transições permitidas
    transicoes_validas = {
        'aguardando': ['em_execucao', 'cancelada'],
        'em_execucao': ['pausada', 'concluida', 'cancelada'],
        'pausada': ['em_execucao', 'cancelada'],
        'concluida': [],
        'cancelada': [],
    }
```

### 2. **Sequência de Eventos de Tempo**

Implementado no método `clean()` do modelo `Tempo`:

```python
def clean(self):
    # Valida sequência lógica
    sequencias_validas = {
        'inicio': ['pausa', 'fim'],
        'pausa': ['retomada'],
        'retomada': ['pausa', 'fim'],
        'fim': [],
    }
```

## Otimizações de Performance

### 1. **Select Related**
```python
OrdemServico.objects.select_related('producao', 'talhao', 'solicitante')
```
Reduz queries ao buscar relacionamentos 1:1 e N:1

### 2. **Prefetch Related**
```python
.prefetch_related('pessoas_responsaveis__pessoa', 'tempos')
```
Otimiza queries de relacionamentos M:N

### 3. **Paginação**
```python
paginate_by = 20
```
Limita registros por página

### 4. **Índices Automáticos**
- Django cria índices automaticamente para ForeignKeys
- Campos `unique=True` também recebem índices

## Segurança

### 1. **Proteção CSRF**
- Tokens CSRF em todos os formulários
- Middleware ativo

### 2. **SQL Injection Prevention**
- Django ORM sanitiza automaticamente queries
- Uso de parametrização

### 3. **XSS Prevention**
- Template engine escapa HTML automaticamente
- `|safe` usado apenas quando necessário

### 4. **Autenticação**
- `@login_required` em views sensíveis
- Sistema de permissões do Django

## Fluxo de Dados

### Criação de Ordem de Serviço

```
1. Usuário preenche formulário
   ↓
2. View valida dados (form.is_valid())
   ↓
3. Model salva no banco (form.save())
   ↓
4. Trigger cria Andamento inicial
   ↓
5. Redirect para página de detalhes
```

### Mudança de Status

```
1. Técnico solicita mudança
   ↓
2. View recebe request
   ↓
3. Model valida transição (clean())
   ↓
4. Se válido: salva Andamento
   ↓
5. Adiciona pessoa responsável
   ↓
6. Retorna confirmação
```

### Registro de Tempo

```
1. Técnico registra evento
   ↓
2. View valida sequência
   ↓
3. Model verifica último evento
   ↓
4. Se válido: cria registro de Tempo
   ↓
5. Atualiza histórico
```

## Extensibilidade

### Pontos de Extensão

1. **Novos Catálogos**: Adicionar modelos seguindo padrão existente
2. **Novos Status**: Estender `STATUS_CHOICES` e transições
3. **Novos Relatórios**: Criar views e templates específicos
4. **API REST**: Adicionar Django REST Framework
5. **Notificações**: Integrar signals do Django

### Módulos Futuros

- **API RESTful**: Para integração mobile
- **WebSockets**: Para atualizações em tempo real
- **Celery**: Para tarefas assíncronas
- **Redis**: Para cache
- **Elasticsearch**: Para busca avançada

## Limitações Conhecidas

1. **Sem Soft Delete**: Exclusões são permanentes (mitigado por PROTECT)
2. **Sem Versionamento**: Não há histórico de alterações de registros
3. **Autenticação Básica**: Usa sistema padrão do Django
4. **Sem Cache**: Queries sempre vão ao banco
5. **Monolítico**: Não há separação de microserviços

## Escalabilidade

### Vertical (Curto Prazo)
- Aumentar recursos do servidor PostgreSQL
- Otimizar queries complexas
- Adicionar índices específicos

### Horizontal (Longo Prazo)
- Separar banco de dados (read replicas)
- Implementar cache distribuído (Redis)
- Load balancer para múltiplas instâncias Django
- CDN para arquivos estáticos

## Manutenibilidade

### Boas Práticas Implementadas

1. **Código Documentado**: Docstrings em modelos e funções
2. **Nomenclatura Clara**: Nomes descritivos em português
3. **Separação de Responsabilidades**: Models, Views, Forms separados
4. **DRY (Don't Repeat Yourself)**: Reutilização de código
5. **Convenções Django**: Seguindo padrões do framework

### Estrutura de Arquivos Organizada

```
solicita/
├── models.py          # Modelos (20+ classes)
├── admin.py           # Configuração admin
├── views.py           # Lógica de views
├── forms.py           # Formulários
├── urls.py            # Rotas
├── apps.py            # Configuração app
└── migrations/        # Migrações de BD
```

## Conclusão

A arquitetura do Sistema Solicita foi projetada para:

✅ **Robustez**: Integridade referencial e validações rigorosas
✅ **Rastreabilidade**: Auditoria completa de operações
✅ **Manutenibilidade**: Código organizado e documentado
✅ **Extensibilidade**: Fácil adição de novos recursos
✅ **Performance**: Otimizações de queries implementadas
✅ **Segurança**: Proteções padrão do Django ativas

O sistema atende a todos os requisitos funcionais do PRD e está preparado para crescer conforme as necessidades da organização.
