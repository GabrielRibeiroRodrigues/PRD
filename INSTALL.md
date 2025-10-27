# Guia de Instalação - Sistema Solicita

## Instalação Rápida (Windows)

### 1. Pré-requisitos

Certifique-se de ter instalado:
- Python 3.8 ou superior ([download](https://www.python.org/downloads/))
- PostgreSQL 12 ou superior ([download](https://www.postgresql.org/download/))
- Git (opcional)

### 2. Preparar o Ambiente

Abra o PowerShell na pasta do projeto:

```powershell
cd c:\Users\12265587630\PRD
```

### 3. Criar Ambiente Virtual

```powershell
python -m venv venv
.\venv\Scripts\activate
```

Você verá `(venv)` no início da linha de comando.

### 4. Instalar Dependências

```powershell
pip install -r requirements.txt
```

Aguarde a instalação de todos os pacotes.

### 5. Configurar PostgreSQL

#### 5.1. Abrir pgAdmin ou psql

Conecte-se ao PostgreSQL e execute:

```sql
-- Criar banco de dados
CREATE DATABASE solicita_db;

-- Criar usuário
CREATE USER solicita_user WITH PASSWORD 'SuaSenhaSegura123';

-- Configurar usuário
ALTER ROLE solicita_user SET client_encoding TO 'utf8';
ALTER ROLE solicita_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE solicita_user SET timezone TO 'America/Sao_Paulo';

-- Conceder permissões
GRANT ALL PRIVILEGES ON DATABASE solicita_db TO solicita_user;
```

### 6. Configurar Variáveis de Ambiente

#### 6.1. Copiar arquivo de exemplo

```powershell
copy .env.example .env
```

#### 6.2. Editar o arquivo .env

Abra o arquivo `.env` em um editor de texto e configure:

```ini
# Database Configuration
DB_NAME=solicita_db
DB_USER=solicita_user
DB_PASSWORD=SuaSenhaSegura123
DB_HOST=localhost
DB_PORT=5432

# Django Settings
SECRET_KEY=cole-aqui-uma-chave-secreta-gerada
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

#### 6.3. Gerar SECRET_KEY

Execute no PowerShell:

```powershell
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Copie a chave gerada e cole no arquivo `.env` na linha `SECRET_KEY`.

### 7. Aplicar Migrações do Banco de Dados

```powershell
python manage.py makemigrations
python manage.py migrate
```

Você verá mensagens confirmando a criação das tabelas.

### 8. Criar Superusuário

```powershell
python manage.py createsuperuser
```

Forneça as informações solicitadas:
- Username (ex: admin)
- Email (ex: admin@exemplo.com)
- Password (use uma senha forte)

### 9. Coletar Arquivos Estáticos

```powershell
python manage.py collectstatic --noinput
```

### 10. Iniciar o Servidor

```powershell
python manage.py runserver
```

Você verá:
```
Starting development server at http://127.0.0.1:8000/
```

### 11. Acessar o Sistema

Abra seu navegador e acesse:

- **Interface Principal**: http://localhost:8000/
- **Admin Django**: http://localhost:8000/admin/

Use as credenciais do superusuário criado no passo 8.

## Configuração Inicial do Sistema

### 1. Acessar o Admin

1. Vá para http://localhost:8000/admin/
2. Faça login com o superusuário

### 2. Cadastrar Dados Básicos (Ordem Recomendada)

#### a) Estrutura Física
1. **Áreas**: Cadastre as áreas da organização
2. **Talhões**: Cadastre os talhões de cada área

#### b) Estrutura Organizacional
1. **Super-Setores**: Cadastre os super-setores
2. **Setores**: Cadastre os setores de cada super-setor
3. **Sub-Setores**: Cadastre os sub-setores

#### c) Catálogo de Serviços
1. **Tipos de Serviço**: Cadastre as categorias
2. **Serviços**: Cadastre os serviços de cada tipo

#### d) Recursos e Insumos
1. **Tipos de Recurso**: Cadastre as categorias de recursos
2. **Recursos**: Cadastre os recursos
3. **Produtos**: Cadastre os produtos/insumos
4. **Tipos de EPI**: Cadastre as categorias de EPIs
5. **EPIs**: Cadastre os EPIs

#### e) Produções
1. **Produções**: Crie as produções/projetos
2. **Etapas**: Defina as etapas de cada produção
3. **Serviços das Etapas**: Associe serviços às etapas

#### f) Associações (Opcional)
1. **Serviço-Recurso**: Associe recursos padrão aos serviços
2. **Serviço-Produto**: Associe produtos aos serviços
3. **Serviço-EPI**: Associe EPIs aos serviços

### 3. Criar Usuários Adicionais

No admin, vá em **Autenticação e Autorização** → **Usuários** → **Adicionar Usuário**

Tipos de usuários:
- **Coordenadores**: Podem criar e gerenciar OS
- **Técnicos**: Executam e atualizam status
- **Gestores**: Visualizam relatórios

## Troubleshooting

### Erro: "No module named 'psycopg2'"

```powershell
pip install psycopg2-binary
```

### Erro: "OperationalError: could not connect to server"

Verifique se:
1. PostgreSQL está rodando
2. Credenciais no `.env` estão corretas
3. Firewall não está bloqueando a porta 5432

### Erro: "django.db.utils.OperationalError: FATAL: database does not exist"

Execute novamente os comandos do passo 5 (Configurar PostgreSQL).

### Erro: "DisallowedHost"

Adicione o host no arquivo `.env`:
```ini
ALLOWED_HOSTS=localhost,127.0.0.1,seu-ip-aqui
```

### Porta 8000 já está em uso

Use outra porta:
```powershell
python manage.py runserver 8080
```

## Parar o Servidor

Pressione `Ctrl + C` no terminal onde o servidor está rodando.

## Desativar Ambiente Virtual

```powershell
deactivate
```

## Backup do Banco de Dados

```powershell
# No PostgreSQL
pg_dump -U solicita_user solicita_db > backup.sql
```

## Restaurar Backup

```powershell
# No PostgreSQL
psql -U solicita_user solicita_db < backup.sql
```

## Próximos Passos

Após a instalação, consulte o [README.md](README.md) para:
- Fluxo de trabalho do sistema
- Uso das funcionalidades
- Regras de negócio
- Documentação dos modelos

## Suporte

Em caso de problemas:
1. Verifique os logs: `python manage.py runserver` mostra erros no console
2. Consulte a documentação do Django: https://docs.djangoproject.com/
3. Revise as configurações do `.env`
