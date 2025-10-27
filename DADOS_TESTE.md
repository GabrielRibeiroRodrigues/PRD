# 🎲 Populando o Banco com Dados de Teste

## 📋 Visão Geral

Foi criado um comando Django customizado para popular o banco de dados com dados fictícios de teste de forma automática.

---

## 🚀 Como Usar

### Opção 1: Popular o Banco (Recomendado)

```powershell
python manage.py populate_db
```

Este comando irá criar automaticamente:
- ✅ 8 usuários (3 coordenadores + 5 técnicos)
- ✅ 5 áreas com 25 talhões
- ✅ 4 super-setores com setores e sub-setores
- ✅ 5 tipos de serviço com ~20 serviços
- ✅ 3 tipos de recurso com ~12 recursos
- ✅ 7 produtos
- ✅ 5 tipos de EPI com ~10 EPIs
- ✅ 3 produções com etapas
- ✅ 20 ordens de serviço completas
- ✅ Andamentos e tempos registrados

### Opção 2: Limpar e Popular do Zero

```powershell
python manage.py populate_db --clear
```

⚠️ **ATENÇÃO**: Esta opção apaga TODOS os dados existentes (exceto superusuários) antes de popular!

---

## 👤 Usuários Criados

### Coordenadores (Solicitantes)
| Username | Senha | Nome |
|----------|-------|------|
| coordenador1 | senha123 | Coordenador 1 |
| coordenador2 | senha123 | Coordenador 2 |
| coordenador3 | senha123 | Coordenador 3 |

### Técnicos (Executores)
| Username | Senha | Nome |
|----------|-------|------|
| tecnico1 | senha123 | Técnico 1 |
| tecnico2 | senha123 | Técnico 2 |
| tecnico3 | senha123 | Técnico 3 |
| tecnico4 | senha123 | Técnico 4 |
| tecnico5 | senha123 | Técnico 5 |

---

## 📊 Dados Criados

### Estrutura Física
```
5 Áreas
├── Área Norte (5 talhões)
├── Área Sul (5 talhões)
├── Área Leste (5 talhões)
├── Área Oeste (5 talhões)
└── Área Central (5 talhões)
```

### Estrutura Organizacional
```
4 Super-Setores
├── Operações (3 setores, 6 sub-setores)
├── Logística (3 setores, 6 sub-setores)
├── Manutenção (3 setores, 6 sub-setores)
└── Qualidade (3 setores, 6 sub-setores)
```

### Catálogo de Serviços
```
Manutenção
├── Troca de óleo
├── Revisão geral
├── Calibragem
└── Limpeza de filtros

Limpeza
├── Limpeza de área
├── Desinfecção
└── Organização

Instalação
├── Instalação elétrica
├── Instalação hidráulica
└── Montagem

Colheita
├── Colheita manual
├── Colheita mecanizada
└── Seleção

Plantio
├── Preparo de solo
├── Plantio
└── Adubação
```

### Recursos
```
Veículos
├── Trator John Deere
├── Caminhão Ford
├── Pickup Toyota
└── Van Fiat

Ferramentas
├── Chave inglesa
├── Martelo
├── Furadeira
└── Serra elétrica

Equipamentos
├── Gerador
├── Compressor
├── Solda
└── Empilhadeira
```

### Produtos
- Óleo lubrificante 15W40 (Litro)
- Filtro de óleo (Unidade)
- Filtro de ar (Unidade)
- Graxa (Kg)
- Adubo NPK (Saco 50kg)
- Sementes (Kg)
- Defensivo agrícola (Litro)

### EPIs
```
Proteção da Cabeça
├── Capacete
└── Boné árabe

Proteção dos Olhos
├── Óculos de segurança
└── Protetor facial

Proteção das Mãos
├── Luvas de couro
└── Luvas de borracha

Proteção dos Pés
├── Botina de segurança
└── Bota de borracha

Proteção do Corpo
├── Macacão
└── Colete refletivo
```

### Produções
```
1. Safra 2024
   ├── Preparação
   ├── Execução
   └── Finalização

2. Manutenção Preventiva Q1
   ├── Preparação
   ├── Execução
   └── Finalização

3. Projeto Expansão Norte
   ├── Preparação
   ├── Execução
   └── Finalização
```

### Ordens de Serviço
- **20 OSs** numeradas de OS-2024-001 a OS-2024-020
- Cada OS contém:
  - ✅ 2-3 serviços atribuídos
  - ✅ 1-2 técnicos responsáveis
  - ✅ 1-2 recursos alocados
  - ✅ Histórico de andamentos
  - ✅ Registros de tempo (início, pausa, retomada, fim)

---

## 🎯 Exemplo de Uso Completo

### 1. Primeiro Acesso

```powershell
# 1. Aplicar migrações
python manage.py migrate

# 2. Criar superusuário
python manage.py createsuperuser

# 3. Popular com dados de teste
python manage.py populate_db

# 4. Iniciar servidor
python manage.py runserver
```

### 2. Acessar o Sistema

1. **Dashboard**: http://localhost:8000/
   - Login com qualquer usuário criado
   - Veja estatísticas e OS recentes

2. **Admin**: http://localhost:8000/admin/
   - Login com superusuário
   - Explore todos os dados criados

### 3. Testar Fluxos

#### Como Coordenador:
```
Login: coordenador1 / senha123

1. Ver dashboard com 20 OSs
2. Criar nova OS
3. Adicionar serviços e recursos
4. Ver detalhes das OSs existentes
```

#### Como Técnico:
```
Login: tecnico1 / senha123

1. Ver OSs atribuídas
2. Alterar status para "Em Execução"
3. Registrar tempos
4. Marcar como concluída
```

---

## 🔄 Resetar Dados

Se quiser resetar tudo e começar do zero:

```powershell
# Opção 1: Limpar e popular novamente
python manage.py populate_db --clear

# Opção 2: Limpar manualmente no shell
python manage.py shell
>>> from solicita.models import *
>>> OrdemServico.objects.all().delete()
>>> Producao.objects.all().delete()
# ... etc
```

---

## 📝 Personalização

Para personalizar os dados criados, edite o arquivo:
```
solicita/management/commands/populate_db.py
```

Você pode modificar:
- Quantidade de usuários
- Nomes de áreas e talhões
- Tipos de serviço
- Quantidade de OSs
- Status das OSs
- E muito mais!

---

## 🧪 Testes

Após popular o banco, você pode:

### Testar Dashboard
```
✅ Ver estatísticas
✅ Ver OSs recentes  
✅ Ver produções ativas
✅ Usar filtros
```

### Testar CRUD de OS
```
✅ Criar nova OS
✅ Editar OS existente
✅ Adicionar serviços
✅ Adicionar recursos
✅ Atribuir pessoas
```

### Testar Rastreamento
```
✅ Alterar status (validações)
✅ Registrar tempos (sequências)
✅ Ver histórico completo
✅ Verificar auditoria
```

### Testar Admin
```
✅ Navegar por todos os modelos
✅ Usar filtros avançados
✅ Buscar registros
✅ Editar dados
```

---

## 📊 Verificar Dados Criados

```powershell
python manage.py shell
```

```python
from solicita.models import *
from django.contrib.auth.models import User

# Contar registros
print(f"Usuários: {User.objects.count()}")
print(f"Áreas: {Area.objects.count()}")
print(f"Talhões: {Talhao.objects.count()}")
print(f"Serviços: {Servico.objects.count()}")
print(f"Recursos: {Recurso.objects.count()}")
print(f"Produções: {Producao.objects.count()}")
print(f"OSs: {OrdemServico.objects.count()}")
print(f"Andamentos: {Andamento.objects.count()}")

# Ver primeira OS
os = OrdemServico.objects.first()
print(f"\nPrimeira OS: {os.numero}")
print(f"Status: {os.get_status_atual()}")
print(f"Serviços: {os.os_servicos.count()}")
print(f"Recursos: {os.os_recursos.count()}")
```

---

## 🎯 Casos de Uso Populados

### Cenário 1: OS Aguardando
```
OS-2024-001
├── Status: Aguardando
├── Serviços: 3
├── Recursos: 2
└── Responsáveis: 2 técnicos
```

### Cenário 2: OS Em Execução
```
OS-2024-005
├── Status: Em Execução
├── Tempos: Início registrado
├── Serviços: 2
└── Pode registrar pausa/retomada/fim
```

### Cenário 3: OS Concluída
```
OS-2024-010
├── Status: Concluída
├── Histórico completo
├── Tempos: Início → Pausa → Retomada → Fim
└── Auditoria completa
```

---

## 💡 Dicas

### Para Desenvolvimento
```powershell
# Popular banco de teste
python manage.py populate_db

# Desenvolver e testar

# Se precisar resetar
python manage.py populate_db --clear
```

### Para Demonstração
```powershell
# Popular com dados bonitos
python manage.py populate_db

# Mostrar para cliente/stakeholders

# Manter dados para próxima demo
```

### Para Testes Automatizados
```python
# Em tests.py
from django.core.management import call_command

def setUp(self):
    call_command('populate_db')
    
def test_algo(self):
    # Usar dados populados
    pass
```

---

## 🆘 Troubleshooting

### Erro: "No such table"
```powershell
# Execute as migrações primeiro
python manage.py migrate
```

### Erro: "UNIQUE constraint failed"
```powershell
# Use --clear para limpar antes
python manage.py populate_db --clear
```

### Comando não encontrado
```powershell
# Verifique se a estrutura de pastas existe
solicita/
  management/
    __init__.py
    commands/
      __init__.py
      populate_db.py
```

---

## ✅ Checklist

Antes de popular:
- [ ] Migrações aplicadas (`python manage.py migrate`)
- [ ] Superusuário criado (opcional)
- [ ] Banco PostgreSQL rodando

Depois de popular:
- [ ] Verificar dados criados
- [ ] Fazer login com usuário de teste
- [ ] Testar dashboard
- [ ] Testar criação de OS
- [ ] Testar alteração de status
- [ ] Verificar histórico

---

## 🎉 Pronto!

Agora você tem um banco completo com dados realistas para:
- ✅ Desenvolvimento
- ✅ Testes
- ✅ Demonstrações
- ✅ Treinamento

**Execute**: `python manage.py populate_db`

**E comece a usar o sistema imediatamente!** 🚀
