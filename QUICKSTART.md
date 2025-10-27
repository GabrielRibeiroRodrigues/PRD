# 🚀 Guia Rápido - Sistema Solicita

## Início Rápido em 5 Minutos

### 1️⃣ Executar Setup Automático

```powershell
.\setup.ps1
```

Este script irá:
- ✅ Criar ambiente virtual
- ✅ Instalar dependências
- ✅ Gerar SECRET_KEY
- ✅ Criar arquivo .env

### 2️⃣ Configurar PostgreSQL

Execute no PostgreSQL (pgAdmin ou psql):

```sql
CREATE DATABASE solicita_db;
CREATE USER solicita_user WITH PASSWORD 'SuaSenha123';
GRANT ALL PRIVILEGES ON DATABASE solicita_db TO solicita_user;
```

### 3️⃣ Editar .env

Abra o arquivo `.env` e configure:

```ini
DB_PASSWORD=SuaSenha123
SECRET_KEY=cole-aqui-a-chave-gerada-pelo-setup
```

### 4️⃣ Criar Banco de Dados

```powershell
python manage.py migrate
python manage.py createsuperuser
```

### 5️⃣ Iniciar Servidor

```powershell
python manage.py runserver
```

Acesse: **http://localhost:8000**

---

## 📋 Checklist de Configuração

### Ambiente
- [ ] Python 3.8+ instalado
- [ ] PostgreSQL 12+ instalado e rodando
- [ ] Ambiente virtual criado (`venv`)
- [ ] Dependências instaladas (`pip install -r requirements.txt`)

### Banco de Dados
- [ ] Database `solicita_db` criada
- [ ] Usuário `solicita_user` criado
- [ ] Permissões concedidas
- [ ] Arquivo `.env` configurado

### Django
- [ ] Migrações aplicadas (`migrate`)
- [ ] Superusuário criado (`createsuperuser`)
- [ ] Arquivos estáticos coletados (`collectstatic`)

### Acesso
- [ ] Servidor rodando (`runserver`)
- [ ] Dashboard acessível (http://localhost:8000/)
- [ ] Admin acessível (http://localhost:8000/admin/)

---

## 🎯 Primeiros Passos no Sistema

### 1. Acesse o Admin
**URL**: http://localhost:8000/admin/

**Login**: Use o superusuário criado

### 2. Configure a Estrutura (Nesta Ordem)

#### a) Locais
1. **Áreas** → Adicione áreas (ex: Área Norte, Área Sul)
2. **Talhões** → Adicione talhões para cada área

#### b) Organização
1. **Super-Setores** → Ex: Operações, Logística
2. **Setores** → Ex: Manutenção, Transporte
3. **Sub-Setores** → Divisões específicas

#### c) Catálogo de Serviços
1. **Tipos de Serviço** → Ex: Manutenção, Limpeza
2. **Serviços** → Ex: Troca de óleo, Limpeza de filtro

#### d) Recursos
1. **Tipos de Recurso** → Ex: Veículo, Ferramenta
2. **Recursos** → Ex: Trator, Chave inglesa

#### e) Insumos
1. **Produtos** → Ex: Óleo lubrificante, Filtro
2. **Tipos de EPI** → Ex: Proteção individual
3. **EPIs** → Ex: Capacete, Luvas

#### f) Produções
1. **Produções** → Crie um projeto/safra
2. **Etapas** → Defina etapas da produção
3. **Serviços das Etapas** → Associe serviços

### 3. Crie sua Primeira OS

1. Acesse o **Dashboard** (http://localhost:8000/)
2. Clique em **"Nova Ordem de Serviço"**
3. Preencha:
   - Número: OS-001
   - Produção: Selecione uma produção
   - Local: Selecione um talhão
   - Data Prevista: Hoje
4. Clique em **"Salvar"**

### 4. Adicione Serviços e Recursos

Na página da OS:
1. Clique em **"Adicionar Serviço"**
2. Selecione o serviço desejado
3. Clique em **"Adicionar Recurso"**
4. Especifique quantidade

### 5. Execute a OS

1. Clique em **"Alterar Status"**
2. Mude para **"Em Execução"**
3. Clique em **"Registrar Tempo"**
4. Selecione **"Início"**
5. Continue registrando: Pausa → Retomada → Fim

### 6. Finalize

1. **"Alterar Status"** → **"Concluída"**
2. Visualize o histórico completo

---

## 🎨 Interface

### Dashboard (/)
- Estatísticas gerais
- OS recentes
- Produções ativas
- Ações rápidas

### Ordens de Serviço (/ordens/)
- Lista completa com filtros
- Busca por número, produção
- Filtro por status
- Paginação

### Detalhes da OS (/ordens/{id}/)
- Informações completas
- Serviços atribuídos
- Recursos alocados
- Histórico de status
- Linha do tempo de execução

### Admin (/admin/)
- Gestão completa de catálogos
- Configurações do sistema
- Interface administrativa do Django

---

## 📊 Exemplos de Uso

### Cenário 1: Manutenção Preventiva

1. **Coordenador** cria OS de manutenção
2. Adiciona serviços: Revisão, Troca de óleo
3. Aloca recursos: Trator, Ferramentas
4. Atribui técnico responsável
5. **Técnico** inicia execução
6. Registra tempos: Início → Pausa (almoço) → Retomada → Fim
7. Marca como concluída

### Cenário 2: Operação de Campo

1. **Gestor** cria produção "Safra 2024"
2. Define etapas: Preparo → Plantio → Colheita
3. **Coordenador** cria OS para cada talhão
4. Associa serviços específicos
5. **Técnicos** executam e atualizam status
6. **Gestor** monitora progresso no dashboard

---

## 🔍 Funcionalidades Principais

### ✅ Implementado
- [x] Catálogo completo (Serviços, Recursos, Produtos, EPIs)
- [x] Hierarquias (Setores e Locais)
- [x] Produções e Etapas
- [x] CRUD de Ordens de Serviço
- [x] Rastreamento de Status
- [x] Registro de Tempos
- [x] Histórico completo
- [x] Auditoria automática
- [x] Proteção de dados (on_delete=PROTECT)
- [x] Interface responsiva (Bootstrap 5)
- [x] Relatórios básicos
- [x] Admin Django customizado

### 🚧 Futuras Melhorias
- [ ] API REST
- [ ] Aplicativo mobile
- [ ] Notificações em tempo real
- [ ] Dashboards avançados com gráficos
- [ ] Exportação para Excel/PDF
- [ ] Sistema de permissões granular
- [ ] Gestão de inventário
- [ ] Módulo financeiro

---

## 🛠️ Comandos Úteis

### Desenvolvimento
```powershell
# Ativar ambiente virtual
.\venv\Scripts\activate

# Rodar servidor
python manage.py runserver

# Criar migrações
python manage.py makemigrations

# Aplicar migrações
python manage.py migrate

# Criar superusuário
python manage.py createsuperuser

# Rodar testes
python manage.py test

# Shell interativo
python manage.py shell
```

### Manutenção
```powershell
# Coletar arquivos estáticos
python manage.py collectstatic

# Limpar sessões expiradas
python manage.py clearsessions

# Verificar problemas
python manage.py check
```

---

## 🆘 Resolução de Problemas

### Erro: "ModuleNotFoundError"
```powershell
pip install -r requirements.txt
```

### Erro: "OperationalError: database does not exist"
Crie o banco de dados no PostgreSQL (veja passo 2)

### Erro: "DisallowedHost"
Adicione seu IP ao `ALLOWED_HOSTS` no `.env`

### Servidor não inicia
1. Verifique se a porta 8000 está livre
2. Tente outra porta: `python manage.py runserver 8080`

### Esqueceu senha do admin
```powershell
python manage.py changepassword seu_username
```

---

## 📚 Documentação Completa

- **README.md**: Visão geral e instalação detalhada
- **INSTALL.md**: Guia passo a passo de instalação
- **ARCHITECTURE.md**: Arquitetura técnica do sistema
- **QUICKSTART.md**: Este guia rápido

---

## 🎯 Próximos Passos

1. ✅ Configurar sistema (checklist acima)
2. ✅ Cadastrar dados básicos no Admin
3. ✅ Criar primeira OS
4. ✅ Testar fluxo completo
5. 📖 Ler documentação completa
6. 🚀 Começar a usar em produção!

---

**Sistema pronto para uso!** 🎉

Para suporte completo, consulte [README.md](README.md) e [ARCHITECTURE.md](ARCHITECTURE.md).
