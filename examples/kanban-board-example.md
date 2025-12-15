# 📊 Exemplo de Board Kanban - Jira

Este documento mostra um exemplo de como seu board Kanban deve estar estruturado no Jira.

## 🔧 Configuração do Board

### Colunas

1. **Backlog** (sem WIP limit)
2. **Ready** (sem WIP limit)
3. **In Progress** (WIP: 2 por pessoa)
4. **Code Review** (WIP: 2)
5. **Pipeline/Deploy** (WIP: 2)
6. **Done** (sem WIP limit)

### Configurações no Jira

```
Board Settings > Columns:
- Adicionar colunas conforme estrutura acima
- Configurar WIP limits em Board Settings > Column Limits
- Ativar "Column Constraint" para impedir exceder o limite
```

## 📋 Exemplo de Cards

### Card 1: Feature - Nova Funcionalidade
```
Título: Implementar autenticação JWT
Coluna: In Progress
Assignee: João Silva
Labels: backend, security
Story Points: 5

Descrição:
- Implementar middleware de autenticação
- Criar endpoints de login/logout
- Adicionar testes unitários

Checklist DoD:
☐ Pipeline executado com sucesso
☐ Código versionado
☐ Infra validada
☐ Observabilidade (logs de auth)
☐ Documentação da API atualizada
```

### Card 2: Bug - Correção
```
Título: Corrigir timeout no endpoint /api/users
Coluna: Code Review
Assignee: Maria Santos
Labels: bug, performance, backend
Priority: High

Descrição:
Query estava sem índice, causando timeout em listas grandes.

Solução:
- Adicionar índice composto na tabela users
- Implementar paginação
- Adicionar cache Redis

Checklist DoD:
☑ Pipeline executado com sucesso
☑ Código versionado
☑ Infra validada (migration do índice)
☑ Observabilidade (métrica de tempo de resposta)
☐ Documentação atualizada
```

### Card 3: Infra - Melhoria
```
Título: Migrar banco de dados para RDS Multi-AZ
Coluna: Ready
Assignee: Carlos Oliveira
Labels: infra, database, aws
Story Points: 8

Descrição:
Migrar banco atual para RDS com Multi-AZ para alta disponibilidade.

Checklist DoR:
☑ Objetivo técnico claro
☑ Impacto identificado (downtime de ~2h)
☑ Critério de sucesso (failover < 60s)
☑ Rollback definido (manter instância antiga por 7 dias)

Plano:
1. Criar RDS Multi-AZ
2. Configurar replicação
3. Testar failover em staging
4. Migrar produção em janela de manutenção
5. Monitorar por 48h
```

### Card 4: Hotfix
```
Título: [HOTFIX] Corrigir vazamento de memória
Coluna: Pipeline/Deploy
Assignee: Ana Costa
Labels: hotfix, critical, backend
Priority: Highest

Descrição:
Aplicação consumindo toda memória disponível após ~6h.

Causa Raiz:
Conexões websocket não sendo fechadas corretamente.

Solução:
- Adicionar timeout nas conexões
- Implementar cleanup automático
- Aumentar limites de memória temporariamente

Status:
- Código revisado ✅
- Pipeline verde ✅
- Aguardando deploy manual
```

## 📊 Métricas do Board (Exemplo Semanal)

### Semana 12/12 - 18/12

| Métrica | Valor | Trend |
|---------|-------|-------|
| Lead Time Médio | 3.2 dias | ⬇️ -0.5d |
| Cards Concluídos | 12 | ⬆️ +3 |
| Taxa de Falha Pipeline | 8% | ⬇️ -2% |
| WIP Médio | 6 cards | ➡️ estável |
| Bloqueios | 1 | ⬇️ -2 |

### Análise

**✅ Pontos Positivos:**
- Lead time melhorou significativamente
- Menos bloqueios que semana anterior
- Taxa de falha do pipeline em queda

**⚠️ Pontos de Atenção:**
- WIP no limite superior em alguns momentos
- 1 card ficou bloqueado por 2 dias (dependência externa)

**🎯 Ações:**
- Continuar focando em respeitar WIP limits
- Mapear dependências externas no DoR

## 🏷️ Labels Recomendados

### Por Tipo
- `feature` - Nova funcionalidade
- `bug` - Correção de bug
- `hotfix` - Correção urgente
- `tech-debt` - Débito técnico
- `infra` - Infraestrutura
- `docs` - Documentação

### Por Área
- `frontend`
- `backend`
- `database`
- `devops`
- `security`

### Por Prioridade (Jira nativo)
- `Highest` - Crítico
- `High` - Alto
- `Medium` - Médio
- `Low` - Baixo

## 🔄 Rotinas com o Board

### Diária (Check-in - 10 min)
1. Revisar cards em "Code Review" - alguém aguardando review?
2. Verificar cards em "Pipeline/Deploy" - algum bloqueio?
3. Identificar cards parados há mais de 2 dias

### Semanal (Review - 30 min)
1. Analisar métricas (Lead Time, throughput, falhas)
2. Identificar gargalos
3. Ajustar prioridades do backlog
4. Celebrar entregas! 🎉

### Mensal (Retrospectiva)
1. Revisar mudanças no processo
2. Avaliar efetividade dos WIP limits
3. Propor melhorias
4. Atualizar playbook se necessário

## 💡 Dicas de Uso

1. **Mantenha atualizado**: Mova cards imediatamente quando mudar de status
2. **Use comentários**: Documente decisões e bloqueios nos cards
3. **Anexe evidências**: Screenshots, logs, links para PRs
4. **Marque pessoas**: Use @mention para chamar atenção
5. **Revise regularmente**: Faça limpeza de cards antigos

## 🚨 Sinais de Alerta

- ⚠️ **Muitos cards em Code Review**: Time não está fazendo reviews
- ⚠️ **WIP sempre no limite**: Talvez os limites estejam muito altos
- ⚠️ **Cards antigos no board**: Possível abandono ou falta de priorização
- ⚠️ **Lead time aumentando**: Investigar gargalos no fluxo
- ⚠️ **Pipeline/Deploy sempre cheio**: Problemas na automação

---

**💡 Use este exemplo como base para configurar seu board no Jira!**

