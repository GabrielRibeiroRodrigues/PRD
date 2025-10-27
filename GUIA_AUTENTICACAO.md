# 🔐 Guia de Autenticação e Minhas Ordens

## ✅ O Que Foi Implementado

### 1. Sistema de Autenticação
- ✅ Página de login estilizada com Bootstrap
- ✅ Logout funcional
- ✅ Redirecionamento automático após login
- ✅ Proteção de rotas com `@login_required`
- ✅ Mensagens de feedback

### 2. Minhas Ordens
- ✅ Página dedicada para ver OSs onde você está envolvido
- ✅ Mostra OSs onde você é:
  - Solicitante
  - Executor (pessoa atribuída)
  - Responsável por andamentos
- ✅ Filtro por status
- ✅ Badge "Você" quando é o solicitante

### 3. Ações Rápidas
- ✅ **Iniciar**: Muda status para "Em Execução" e registra início
- ✅ **Pausar**: Pausa a execução
- ✅ **Retomar**: Retoma após pausa
- ✅ **Finalizar**: Registra fim e marca como concluída
- ✅ Validações automáticas de sequência
- ✅ Salvamento no banco de dados

---

## 🚀 Como Usar

### 1. Fazer Login

**URL**: http://localhost:8000/login/

**Usuários de Teste** (criados pelo `populate_db`):
```
Coordenadores:
- coordenador1 / senha123
- coordenador2 / senha123
- coordenador3 / senha123

Técnicos:
- tecnico1 / senha123
- tecnico2 / senha123
- tecnico3 / senha123
- tecnico4 / senha123
- tecnico5 / senha123
```

### 2. Acessar Minhas Ordens

**Opções para acessar:**
1. Menu superior: **Minhas Ordens**
2. Dropdown do usuário: **Minhas Ordens**
3. URL direta: http://localhost:8000/minhas-ordens/

**O que você verá:**
- Todas as OSs onde você está envolvido
- Status atual de cada OS
- Botões de ação rápida conforme o status
- Filtro por status

### 3. Executar uma OS

#### Cenário 1: Iniciar Execução

```
1. Acesse "Minhas Ordens"
2. Encontre uma OS com status "Aguardando"
3. Clique no botão verde "Iniciar" (▶️)
4. A OS mudará para "Em Execução"
5. Um registro de tempo "Início" será criado automaticamente
```

**O que acontece no banco:**
```sql
-- Cria novo andamento
INSERT INTO andamento (ordem_servico_id, status, observacoes)
VALUES (1, 'em_execucao', 'Iniciado pelo técnico');

-- Registra pessoa responsável
INSERT INTO andamento_pessoa (andamento_id, pessoa_id)
VALUES (1, current_user_id);

-- Registra tempo de início
INSERT INTO tempo (andamento_id, tipo, observacoes, data_hora)
VALUES (1, 'inicio', 'Iniciado por Técnico 1', NOW());
```

#### Cenário 2: Pausar

```
1. Com uma OS "Em Execução"
2. Clique no botão amarelo "Pausar" (⏸️)
3. Um registro de tempo "Pausa" será criado
```

**O que acontece no banco:**
```sql
INSERT INTO tempo (andamento_id, tipo, observacoes, data_hora)
VALUES (1, 'pausa', 'Pausado por Técnico 1', NOW());
```

#### Cenário 3: Retomar

```
1. Com uma OS pausada
2. Clique no botão azul "Retomar" (↻)
3. Um registro de tempo "Retomada" será criado
```

**O que acontece no banco:**
```sql
INSERT INTO tempo (andamento_id, tipo, observacoes, data_hora)
VALUES (1, 'retomada', 'Retomado por Técnico 1', NOW());
```

#### Cenário 4: Finalizar

```
1. Com uma OS "Em Execução" (não pausada)
2. Clique no botão verde "Finalizar" (✔️)
3. Registra tempo "Fim"
4. Muda status para "Concluída"
```

**O que acontece no banco:**
```sql
-- Registra fim
INSERT INTO tempo (andamento_id, tipo, observacoes, data_hora)
VALUES (1, 'fim', 'Finalizado por Técnico 1', NOW());

-- Muda status para concluída
INSERT INTO andamento (ordem_servico_id, status, observacoes)
VALUES (1, 'concluida', 'OS concluída');

-- Registra responsável
INSERT INTO andamento_pessoa (andamento_id, pessoa_id)
VALUES (2, current_user_id);
```

---

## 📊 Fluxo Completo de Exemplo

### Login como Técnico

```powershell
# 1. Acesse http://localhost:8000/login/
# 2. Login: tecnico1
# 3. Senha: senha123
```

### Visualizar Minhas Ordens

```
✅ Dashboard → Minhas Ordens
✅ Você verá OSs onde está atribuído
✅ Exemplo: OS-2024-001, OS-2024-005, etc.
```

### Executar OS-2024-001

```
Status Inicial: Aguardando
↓
[Clique em "Iniciar"]
↓
Status: Em Execução
Tempo: Início registrado (10:00)
↓
[Trabalhe...]
↓
[Clique em "Pausar"]
↓
Tempo: Pausa registrada (12:00)
↓
[Almoço...]
↓
[Clique em "Retomar"]
↓
Tempo: Retomada registrada (13:00)
↓
[Continue trabalhando...]
↓
[Clique em "Finalizar"]
↓
Tempo: Fim registrado (17:00)
Status: Concluída
```

---

## 🎯 Casos de Uso

### Caso 1: Técnico Executa OS

**Ator**: Técnico 1  
**Objetivo**: Executar OS-2024-001

**Passos:**
1. Login como `tecnico1`
2. Acessa "Minhas Ordens"
3. Encontra OS-2024-001
4. Clica em "Iniciar"
5. Trabalha na OS
6. Clica em "Pausar" para almoço
7. Clica em "Retomar" após almoço
8. Finaliza o trabalho
9. Clica em "Finalizar"

**Resultado:**
- ✅ OS marcada como "Concluída"
- ✅ Histórico completo de tempos
- ✅ Auditoria de responsável

### Caso 2: Coordenador Monitora

**Ator**: Coordenador 1  
**Objetivo**: Acompanhar OSs criadas

**Passos:**
1. Login como `coordenador1`
2. Acessa "Minhas Ordens"
3. Vê todas as OSs que criou
4. Verifica status de cada uma
5. Pode clicar para ver detalhes completos

**Resultado:**
- ✅ Visão de todas as OSs solicitadas
- ✅ Status atual de cada uma
- ✅ Histórico de execução

### Caso 3: Ver Detalhes de Uma OS

**Ator**: Qualquer usuário envolvido  
**Objetivo**: Ver informações completas

**Passos:**
1. Acessa "Minhas Ordens"
2. Clica no ícone 👁️ em uma OS
3. Vê:
   - Informações básicas
   - Serviços atribuídos
   - Recursos alocados
   - Histórico de andamentos
   - Eventos de tempo
   - Botões de ação rápida

---

## 🔒 Segurança e Permissões

### Controle de Acesso

**Quem pode executar ações rápidas:**
- ✅ Solicitante da OS
- ✅ Pessoas atribuídas aos serviços da OS
- ❌ Outros usuários (recebem erro)

**Código de verificação:**
```python
if not (ordem.solicitante == request.user or 
        ordem.os_servicos.filter(pessoas_atribuidas__pessoa=request.user).exists()):
    messages.error(request, 'Você não tem permissão para esta ação.')
    return redirect(...)
```

### Validações Automáticas

**Transições de Status:**
```
Aguardando → Em Execução ✅
Aguardando → Concluída ❌
Em Execução → Pausada ✅
Em Execução → Concluída ✅
Concluída → Pausada ❌
```

**Sequências de Tempo:**
```
[Nenhum] → Início ✅
Início → Pausa ✅
Início → Retomada ❌
Pausa → Retomada ✅
Pausa → Fim ❌
Retomada → Pausa ✅
Retomada → Fim ✅
```

---

## 📱 Interface

### Navegação

```
Navbar Superior:
├── Início
├── Minhas Ordens ⭐ (NOVO)
├── Todas as Ordens
├── Relatórios
├── Administração
└── [Usuário] ▼
    ├── Minhas Ordens
    ├── Alterar Senha
    └── Sair ⭐ (NOVO)
```

### Minhas Ordens

```
╔═══════════════════════════════════════════════════╗
║  Minhas Ordens de Serviço                         ║
╠═══════════════════════════════════════════════════╣
║  Total: 5 OSs                                     ║
║                                                   ║
║  [Filtrar por Status ▼] [Buscar]                 ║
║                                                   ║
║  ┌─────────────────────────────────────────────┐ ║
║  │ OS-2024-001 │ Safra 2024 │ Aguardando      │ ║
║  │ Ações: [👁️] [▶️ Iniciar]                     │ ║
║  └─────────────────────────────────────────────┘ ║
║                                                   ║
║  ┌─────────────────────────────────────────────┐ ║
║  │ OS-2024-005 │ Manutenção │ Em Execução     │ ║
║  │ Ações: [👁️] [⏸️ Pausar] [✔️ Finalizar]      │ ║
║  └─────────────────────────────────────────────┘ ║
╚═══════════════════════════════════════════════════╝
```

### Detalhes da OS com Ações Rápidas

```
╔═══════════════════════════════════════════════════╗
║  OS-2024-001                                      ║
║  Status: Em Execução                              ║
╠═══════════════════════════════════════════════════╣
║  Informações │ Serviços │ Recursos │ Histórico   ║
║                                                   ║
║  ┌─────────────────────────────────────────────┐ ║
║  │  Ações Rápidas                              │ ║
║  ├─────────────────────────────────────────────┤ ║
║  │  [⏸️ Pausar]                                 │ ║
║  │  [✔️ Finalizar OS]                          │ ║
║  └─────────────────────────────────────────────┘ ║
╚═══════════════════════════════════════════════════╝
```

---

## 🧪 Testando

### Teste 1: Login/Logout

```powershell
# 1. Acesse http://localhost:8000/
# 2. Será redirecionado para /login/
# 3. Login com tecnico1 / senha123
# 4. Veja mensagem "Bem-vindo, Técnico 1!"
# 5. Clique em seu nome → Sair
# 6. Veja mensagem "Você saiu do sistema"
```

### Teste 2: Minhas Ordens

```powershell
# 1. Login como tecnico1
# 2. Clique em "Minhas Ordens"
# 3. Veja lista de OSs onde você está atribuído
# 4. Use filtro por status
# 5. Clique em ver detalhes (👁️)
```

### Teste 3: Fluxo Completo

```powershell
# 1. Login como tecnico1
# 2. Minhas Ordens → Encontre OS com status "Aguardando"
# 3. Clique em "Iniciar" (▶️)
# 4. Veja mensagem "OS iniciada com sucesso!"
# 5. Status mudou para "Em Execução"
# 6. Clique em detalhes da OS
# 7. Veja histórico com registro de tempo "Início"
# 8. Clique em "Pausar" (⏸️)
# 9. Veja mensagem "OS pausada com sucesso!"
# 10. Clique em "Retomar" (↻)
# 11. Clique em "Finalizar" (✔️)
# 12. Status mudou para "Concluída"
```

---

## 📊 Auditoria e Rastreabilidade

### O Que É Registrado

**Cada ação cria registros no banco:**

```sql
-- Exemplo de histórico completo
SELECT 
    a.status,
    a.observacoes,
    a.data_cadastro,
    ap.pessoa_id,
    t.tipo as tipo_tempo,
    t.data_hora
FROM andamento a
LEFT JOIN andamento_pessoa ap ON ap.andamento_id = a.id
LEFT JOIN tempo t ON t.andamento_id = a.id
WHERE a.ordem_servico_id = 1
ORDER BY a.data_cadastro, t.data_hora;
```

**Resultado:**
```
status      | observacoes         | data_cadastro | pessoa_id | tipo_tempo | data_hora
------------|---------------------|---------------|-----------|------------|-------------------
aguardando  | OS criada           | 2024-10-27... | 1         | NULL       | NULL
em_execucao | Iniciado pelo técn  | 2024-10-27... | 3         | inicio     | 2024-10-27 10:00
em_execucao | Iniciado pelo técn  | 2024-10-27... | 3         | pausa      | 2024-10-27 12:00
em_execucao | Iniciado pelo técn  | 2024-10-27... | 3         | retomada   | 2024-10-27 13:00
em_execucao | Iniciado pelo técn  | 2024-10-27... | 3         | fim        | 2024-10-27 17:00
concluida   | OS concluída        | 2024-10-27... | 3         | NULL       | NULL
```

---

## ✅ Checklist de Funcionalidades

### Autenticação
- [x] Página de login
- [x] Logout funcional
- [x] Redirecionamento após login
- [x] Proteção de rotas
- [x] Mensagens de feedback

### Minhas Ordens
- [x] Lista de OSs envolvidas
- [x] Filtro por status
- [x] Badge de solicitante
- [x] Botões de ação na listagem
- [x] Link no navbar

### Ações Rápidas
- [x] Iniciar (Aguardando → Em Execução)
- [x] Pausar (registra pausa)
- [x] Retomar (após pausa)
- [x] Finalizar (→ Concluída)
- [x] Validações de sequência
- [x] Verificação de permissões
- [x] Salvamento no banco
- [x] Mensagens de feedback

### Interface
- [x] Botões em "Minhas Ordens"
- [x] Botões em "Detalhes da OS"
- [x] Cores e ícones distintos
- [x] Responsivo (Bootstrap)

---

## 🎉 Pronto!

Agora você tem:
- ✅ Sistema de login/logout funcional
- ✅ Página "Minhas Ordens" para ver OSs envolvidas
- ✅ Botões de ação rápida (Iniciar/Pausar/Retomar/Finalizar)
- ✅ Tudo salvando no banco com auditoria completa

**Teste agora:**
```
1. python manage.py runserver
2. http://localhost:8000/login/
3. Login: tecnico1 / senha123
4. Minhas Ordens → Iniciar uma OS!
```
