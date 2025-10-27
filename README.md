# Sistema Solicita - Gerenciamento de Ordens de Serviço

Sistema web completo para gerenciamento de ordens de serviço, controle de produções, rastreamento de execução e auditoria de recursos.

## 📋 Visão Geral

O Sistema Solicita é uma aplicação Django que centraliza e otimiza todo o ciclo de vida das ordens de serviço, desde a definição de catálogos até o rastreamento em tempo real da execução.

### Principais Funcionalidades

- ✅ **Catálogo Completo**: Gestão de serviços, recursos, produtos e EPIs
- 📊 **Hierarquias**: Estrutura organizacional (Super-Setores/Setores/Sub-Setores) e física (Áreas/Talhões)
- 🏭 **Produções e Etapas**: Organização de fluxos de trabalho
- 📝 **Ordens de Serviço**: Criação, atribuição e detalhamento
- ⏱️ **Rastreamento**: Histórico completo de status e tempos de execução
- 🔒 **Integridade**: Proteção de dados com `on_delete=PROTECT`
- 📈 **Auditoria**: Registro automático de todas as operações
- 📱 **Interface Responsiva**: Bootstrap 5 para acesso em qualquer dispositivo

## 🚀 Instalação e Configuração

### Pré-requisitos

- Python 3.8+
- PostgreSQL 12+
- pip (gerenciador de pacotes Python)

### Passo 1: Clonar o Repositório

```bash
cd c:\Users\12265587630\PRD
```

### Passo 2: Criar Ambiente Virtual

```powershell
python -m venv venv
.\venv\Scripts\activate
```

### Passo 3: Instalar Dependências

```powershell
pip install -r requirements.txt
```

### Passo 4: Configurar Banco de Dados PostgreSQL

1. Crie um banco de dados PostgreSQL:

```sql
CREATE DATABASE solicita_db;
CREATE USER solicita_user WITH PASSWORD 'sua_senha_aqui';
ALTER ROLE solicita_user SET client_encoding TO 'utf8';
ALTER ROLE solicita_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE solicita_user SET timezone TO 'America/Sao_Paulo';
GRANT ALL PRIVILEGES ON DATABASE solicita_db TO solicita_user;
```

### Passo 5: Configurar Variáveis de Ambiente

1. Copie o arquivo de exemplo:

```powershell
copy .env.example .env
```

2. Edite o arquivo `.env` com suas configurações:

```ini
DB_NAME=solicita_db
DB_USER=solicita_user
DB_PASSWORD=sua_senha_aqui
DB_HOST=localhost
DB_PORT=5432

SECRET_KEY=sua-chave-secreta-super-secreta-aqui
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

### Passo 6: Executar Migrações

```powershell
python manage.py makemigrations
python manage.py migrate
```

### Passo 7: Criar Superusuário

```powershell
python manage.py createsuperuser
```

Siga as instruções para criar um usuário administrador.

### Passo 8: Coletar Arquivos Estáticos

```powershell
python manage.py collectstatic --noinput
```

### Passo 9: Executar o Servidor

```powershell
python manage.py runserver
```

Acesse o sistema em: **http://localhost:8000**

## 🎯 Uso do Sistema

### Interface de Administração

Acesse `/admin/` para gerenciar todos os catálogos e configurações:

1. **Catálogos de Serviços**
   - Tipos de Serviço
   - Serviços
   - Associações com Recursos, Produtos e EPIs

2. **Recursos e Insumos**
   - Tipos de Recurso → Recursos
   - Produtos
   - Tipos de EPI → EPIs

3. **Estrutura Organizacional**
   - Super-Setores → Setores → Sub-Setores

4. **Estrutura Física**
   - Áreas → Talhões

5. **Produções**
   - Produções → Etapas → Serviços

### Interface Web Principal

Acesse `/` para o dashboard e gestão de ordens:

1. **Dashboard**: Visão geral com estatísticas
2. **Ordens de Serviço**: CRUD completo de OS
3. **Relatórios**: Filtros e exportação

### Fluxo de Trabalho Típico

#### 1. Configuração Inicial (Admin)

1. Cadastre **Tipos de Serviço** e **Serviços**
2. Configure **Áreas** e **Talhões**
3. Adicione **Recursos**, **Produtos** e **EPIs**
4. Crie **Produções** e suas **Etapas**

#### 2. Criação de Ordem de Serviço (Coordenador)

1. Acesse "Ordens de Serviço" → "Nova Ordem"
2. Preencha: Número, Produção, Local, Data Prevista
3. Adicione **Serviços** necessários
4. Aloque **Recursos** necessários
5. Atribua **Pessoas** responsáveis

#### 3. Execução (Técnico)

1. Acesse a OS
2. Clique em "Alterar Status" → Mude para "Em Execução"
3. Registre eventos de tempo:
   - **Início**: Começa o trabalho
   - **Pausa**: Interrompe temporariamente
   - **Retomada**: Volta ao trabalho
   - **Fim**: Conclui a execução
4. Altere status para "Concluída"

## 📊 Modelos de Dados

### Catálogos

- `TipoServico`: Categorias de serviços
- `Servico`: Serviços específicos
- `TipoRecurso` / `Recurso`: Recursos categorizados
- `Produto`: Produtos/insumos
- `TipoEPI` / `EPI`: Equipamentos de proteção

### Hierarquias

- `SuperSetor` → `Setor` → `SubSetor`: Estrutura organizacional
- `Area` → `Talhao`: Estrutura física/local

### Produção

- `Producao`: Projeto/produção
- `EtapaProducao`: Etapas da produção
- `EtapaServico`: Serviços de cada etapa

### Ordem de Serviço

- `OrdemServico`: OS principal
- `OSServico`: Serviços da OS
- `OSServicoPessoa`: Pessoas atribuídas
- `OSRecurso`: Recursos alocados

### Rastreamento

- `Andamento`: Histórico de status
- `AndamentoPessoa`: Responsáveis por mudanças
- `Tempo`: Eventos de tempo (início/pausa/retomada/fim)

## 🔒 Regras de Negócio

### Validações de Integridade

1. **Unicidade**: Nomes de tipos e catálogos devem ser únicos
2. **Proteção**: Todos os relacionamentos usam `on_delete=PROTECT`
3. **Combinações Únicas**: Serviço+Recurso, Serviço+Produto, etc.

### Transições de Status (Andamento)

```
Aguardando → Em Execução | Cancelada
Em Execução → Pausada | Concluída | Cancelada
Pausada → Em Execução | Cancelada
Concluída → [FINAL]
Cancelada → [FINAL]
```

### Sequência de Eventos de Tempo

```
[Início] → Pausa | Fim
Pausa → Retomada
Retomada → Pausa | Fim
Fim → [FINAL]
```

## 📈 Métricas de Performance

- Tempo de resposta de listagens: < 3s
- Mudança de status/registro de tempo: < 500ms
- Consultas otimizadas com `select_related` e `prefetch_related`

## 🛠️ Estrutura do Projeto

```
PRD/
├── solicita_project/          # Configurações do Django
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── solicita/                  # Aplicação principal
│   ├── models.py             # 20+ modelos de dados
│   ├── admin.py              # Interface administrativa
│   ├── views.py              # Views e lógica
│   ├── forms.py              # Formulários
│   └── urls.py               # Rotas
├── templates/                 # Templates HTML
│   ├── base.html
│   └── solicita/
│       ├── index.html
│       ├── ordemservico_*.html
│       └── ...
├── static/                    # Arquivos estáticos
├── media/                     # Uploads
├── requirements.txt           # Dependências
├── .env.example              # Exemplo de configuração
└── README.md                 # Esta documentação
```

## 🧪 Testes

Para executar os testes (quando implementados):

```powershell
python manage.py test solicita
```

## 📦 Dependências Principais

- **Django 4.2.7**: Framework web
- **psycopg2-binary 2.9.9**: Driver PostgreSQL
- **python-decouple 3.8**: Gestão de configurações
- **Pillow 10.1.0**: Processamento de imagens

## 🔐 Segurança

- ✅ SECRET_KEY em variável de ambiente
- ✅ DEBUG=False em produção
- ✅ ALLOWED_HOSTS configurado
- ✅ CSRF protection ativo
- ✅ SQL injection prevention (ORM)
- ✅ on_delete=PROTECT para integridade referencial

## 📝 Auditoria

Todos os modelos incluem `data_cadastro` (auto_now_add=True) para rastreabilidade completa.

## 🚧 Fora do Escopo (v1.0)

- Aplicativo móvel nativo
- Gestão de inventário/estoque
- Sistema de autenticação avançado
- Módulo financeiro
- Dashboards BI avançados
- Notificações em tempo real

## 👥 Perfis de Usuário

### Administrador/Gestor
- Configuração de catálogos
- Monitoramento operacional
- Acesso a relatórios completos

### Coordenador/Solicitante
- Criação de OS
- Atribuição de recursos e pessoas
- Acompanhamento de execução

### Técnico/Executor
- Atualização de status
- Registro de tempos
- Execução das tarefas

## 📞 Suporte

Para dúvidas ou problemas:
1. Verifique a documentação
2. Consulte os logs em `debug.log`
3. Acesse o Django Admin para gestão de dados

## 📄 Licença

Copyright © 2024 - Sistema Solicita

---

**Desenvolvido com Django + PostgreSQL + Bootstrap**
