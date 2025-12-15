# 🎨 Guia Visual do Playbook DevOps

Representações visuais dos conceitos e fluxos do playbook.

---

## 📊 Fluxo Kanban

```
┌──────────┐    ┌───────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────────┐    ┌──────┐
│          │    │       │    │             │    │             │    │                 │    │      │
│ Backlog  │───▶│ Ready │───▶│ In Progress │───▶│ Code Review │───▶│ Pipeline/Deploy │───▶│ Done │
│          │    │       │    │             │    │             │    │                 │    │      │
│  ∞ WIP   │    │ ∞ WIP │    │  2/pessoa   │    │    WIP: 2   │    │     WIP: 2      │    │∞ WIP │
└──────────┘    └───────┘    └─────────────┘    └─────────────┘    └─────────────────┘    └──────┘
                                   ▲                                                           │
                                   │                                                           │
                                   └───────────────── Retrospectiva ◄────────────────────────┘
```

### Movimentação de Cards

```
Card Novo
    │
    ▼
┌────────────────────┐
│   DoR OK? ✓        │ ◄─── Checklist Definition of Ready
└────────┬───────────┘
         │ SIM
         ▼
    [Ready] ───────► [In Progress] ───────► [Code Review]
                           │                       │
                           │                       ▼
                           │                  PR Aprovado?
                           │                       │
                           ▼                       │
                      Bloqueio? ──────────────────┘
                           │                       
                           │ NÃO                   
                           ▼                       
                   [Pipeline/Deploy]
                           │
                           ▼
                  ┌────────────────────┐
                  │   DoD OK? ✓        │ ◄─── Checklist Definition of Done
                  └────────┬───────────┘
                           │ SIM
                           ▼
                        [Done]
```

---

## 🔄 Ciclo de Desenvolvimento

```
┌─────────────────────────────────────────────────────────────────┐
│                     Ciclo Completo DevOps                        │
└─────────────────────────────────────────────────────────────────┘

1. PLANEJAMENTO                    2. DESENVOLVIMENTO
   ┌─────────────┐                    ┌──────────────┐
   │ Criar card  │                    │ Criar branch │
   │ no backlog  │───────────────────▶│ feature/*    │
   │ Preencher   │                    │ Desenvolver  │
   │ DoR ✓       │                    │ Commitar     │
   └─────────────┘                    └──────┬───────┘
                                             │
3. CODE REVIEW                               │
   ┌─────────────┐                           │
   │ Abrir PR    │◄──────────────────────────┘
   │ Pipeline ✓  │
   │ Review      │
   │ Aprovar     │
   └──────┬──────┘
          │
4. CI/CD PIPELINE                    5. DEPLOY
   ┌─────────────┐                    ┌──────────────┐
   │ Lint ✓      │                    │ Deploy Stage │
   │ Test ✓      │                    │ Validar      │
   │ Build ✓     │───────────────────▶│ Deploy Prod  │
   │ Security ✓  │                    │ Monitorar    │
   └─────────────┘                    └──────┬───────┘
                                             │
6. OBSERVABILIDADE                           │
   ┌─────────────┐                           │
   │ Logs ✓      │◄──────────────────────────┘
   │ Métricas ✓  │
   │ Alertas ✓   │
   │ DoD OK ✓    │────────────────▶ [DONE]
   └─────────────┘
```

---

## 🌿 Estratégia de Branches

```
main (produção)
  │
  ├─────────────────────────────────────────────────────────────▶ Histórico
  │
  ├──┬─── feature/autenticacao ────┬──▶ merge
  │  │                              │
  │  └─── feature/api-users ────────┘
  │
  ├──┬─── release/v1.2.0 ──────────────▶ merge
  │  │
  │  └─── (preparação de release)
  │
  └────── hotfix/memory-leak ────────────▶ merge direto
           (correção urgente)


Regras:
├─ main: Sempre produção
├─ feature/*: Desenvolvimento normal
├─ release/*: Preparação de versões
└─ hotfix/*: Correções urgentes
```

---

## ⚙️ Pipeline CI/CD

```
                            BITBUCKET PIPELINES
┌─────────────────────────────────────────────────────────────────────┐
│                                                                      │
│  Push Code                                                           │
│      │                                                               │
│      ▼                                                               │
│  ┌────────┐     ┌────────┐     ┌────────┐     ┌──────────┐        │
│  │        │     │        │     │        │     │          │        │
│  │  Lint  │────▶│  Test  │────▶│ Build  │────▶│ Security │        │
│  │        │     │        │     │        │     │   Scan   │        │
│  └───┬────┘     └───┬────┘     └───┬────┘     └────┬─────┘        │
│      │              │              │               │                │
│      ▼              ▼              ▼               ▼                │
│     OK?            OK?            OK?             OK?               │
│      │              │              │               │                │
│      │              │              │               │                │
│  ┌───▼──────────────▼──────────────▼───────────────▼─────┐         │
│  │              Todas etapas OK?                          │         │
│  └───┬──────────────────────────────────────────────┬─────┘         │
│      │ SIM                                           │ NÃO           │
│      ▼                                               ▼               │
│  ┌────────────┐                              ┌─────────────┐        │
│  │   Deploy   │                              │   FALHOU    │        │
│  │  (Manual)  │                              │ Notificar   │        │
│  └────────────┘                              │ Bloquear    │        │
│                                              └─────────────┘        │
└─────────────────────────────────────────────────────────────────────┘

Pipeline Status:
✅ Verde: Tudo OK, pode fazer merge
❌ Vermelho: BLOQUEIO! Prioridade máxima
🟡 Amarelo: Em execução
```

---

## 📈 Dashboard de Métricas

```
╔════════════════════════════════════════════════════════════════╗
║              MÉTRICAS DEVOPS - SEMANA 50/2025                  ║
╠════════════════════════════════════════════════════════════════╣
║                                                                 ║
║  ⏱️  Lead Time        📦 Deploys/Sem      ❌ Taxa Falha       ║
║     3.2 dias            12 deploys          8%                 ║
║     ▼ -0.5d             ▲ +3               ▼ -2%              ║
║                                                                 ║
║  🔧 MTTR                                                        ║
║     45 min                                                      ║
║     ▼ -10min                                                    ║
║                                                                 ║
╠════════════════════════════════════════════════════════════════╣
║  Lead Time Trend (últimas 7 semanas)                           ║
║                                                                 ║
║  5d │                                                           ║
║  4d │ ●                                                         ║
║  3d │   ●   ●                                                   ║
║  2d │       ●   ●   ●   ●                                       ║
║  1d │                                                           ║
║     └─────────────────────────────────────                     ║
║       S44 S45 S46 S47 S48 S49 S50                              ║
║                                                                 ║
╚════════════════════════════════════════════════════════════════╝
```

---

## 👥 Estrutura do Time

```
┌─────────────────────────────────────────┐
│     Time DevOps (2-4 pessoas)           │
└─────────────────────────────────────────┘
            │
            ├─────────────────────────────┐
            │                             │
   ┌────────▼────────┐         ┌──────────▼─────────┐
   │  Coordenador    │         │   Membros do Time  │
   │   DevOps        │         │                    │
   └────────┬────────┘         └──────────┬─────────┘
            │                             │
            │                             │
   ┌────────▼──────────────────────────────▼─────────┐
   │                                                  │
   │  Responsabilidades Compartilhadas:              │
   │                                                  │
   │  • Desenvolvimento de pipelines                 │
   │  • Manutenção de infraestrutura                 │
   │  • Code reviews                                 │
   │  • Documentação                                 │
   │  • Troubleshooting                              │
   │                                                  │
   └──────────────────────────────────────────────────┘

Coordenador adicional:
  ├─ Remover bloqueios
  ├─ Garantir qualidade pipeline
  ├─ Manter fluxo saudável
  └─ Reduzir risco operacional
```

---

## 🔄 Rotina Semanal

```
Segunda-feira
├─ 09:00 - Check-in diário (10min)
├─ 09:30 - Desenvolvimento
└─ 16:00 - Code reviews

Terça-feira
├─ 09:00 - Check-in diário (10min)
├─ 10:00 - 1:1 Técnico (se agendado)
└─ Desenvolvimento

Quarta-feira
├─ 09:00 - Check-in diário (10min)
├─ 14:00 - Review de Métricas (30min)
└─ Desenvolvimento

Quinta-feira
├─ 09:00 - Check-in diário (10min)
├─ 10:00 - 1:1 Técnico (se agendado)
└─ Desenvolvimento

Sexta-feira
├─ 09:00 - Check-in diário (10min)
├─ 15:00 - Retrospectiva Semanal (1h)
└─ Planejamento próxima semana
```

---

## 🚨 Fluxo de Incidente

```
INCIDENTE DETECTADO
        │
        ▼
   ┌─────────┐
   │ P0/P1?  │
   └────┬────┘
        │
    ┌───┴───┐
    │       │
   SIM     NÃO
    │       │
    │       └──▶ Criar card normal
    │
    ▼
HOTFIX MODE
    │
    ├─ 1. Notificar time imediatamente
    │
    ├─ 2. Criar branch hotfix/*
    │
    ├─ 3. Corrigir problema
    │
    ├─ 4. Testar minimamente
    │
    ├─ 5. Deploy rápido (pode pular etapas não críticas)
    │
    ├─ 6. Validar em produção
    │
    └─ 7. Post-mortem (registrar ADR)
```

---

## 📝 Fluxo de ADR

```
Decisão Técnica Importante
         │
         ▼
    ┌─────────┐
    │ Requer  │
    │  ADR?   │
    └────┬────┘
         │
     ┌───┴───┐
     │       │
    SIM     NÃO
     │       │
     │       └──▶ Documentar informalmente
     │
     ▼
┌────────────────┐
│ Criar ADR com: │
├────────────────┤
│ • Contexto     │
│ • Decisão      │
│ • Consequências│
└───────┬────────┘
        │
        ▼
   Revisar com time
        │
        ▼
   Adicionar a docs/engineering-decisions.md
        │
        ▼
   Commitar no repo
```

---

## 🎯 Checklist Visual de DoD

```
╔══════════════════════════════════════╗
║   DEFINITION OF DONE                 ║
╠══════════════════════════════════════╣
║                                      ║
║  ☐  Pipeline executado com sucesso  ║
║      └─ Todas etapas verdes         ║
║                                      ║
║  ☐  Código versionado                ║
║      └─ Merged em main/release      ║
║                                      ║
║  ☐  Infra validada                   ║
║      └─ Terraform plan/apply OK     ║
║                                      ║
║  ☐  Observabilidade                  ║
║      ├─ Logs configurados           ║
║      ├─ Métricas coletadas          ║
║      └─ Alertas definidos           ║
║                                      ║
║  ☐  Documentação atualizada          ║
║      └─ README, ADR, ou Wiki        ║
║                                      ║
╠══════════════════════════════════════╣
║  Todos ✓ ? → Pode mover para DONE   ║
╚══════════════════════════════════════╝
```

---

## 🌐 Arquitetura da Aplicação

```
┌─────────────────────────────────────────────────────────────┐
│                      Streamlit App                          │
│                        (app.py)                             │
└──────────┬──────────────────────────────────────────────────┘
           │
           ├─────┬─────┬─────┬─────┬─────┬─────┬─────┬────────┐
           │     │     │     │     │     │     │     │        │
           ▼     ▼     ▼     ▼     ▼     ▼     ▼     ▼        ▼
         Início Kanban DoR  Rot. Branch ADR  Métr. Check.  Sidebar
                      DoD         Pipe.                Coord.
           │
           ├──▶ CSS customizado
           │
           ├──▶ Componentes interativos
           │    ├─ Checkboxes
           │    ├─ Radio buttons
           │    ├─ Text areas
           │    ├─ Forms
           │    └─ Gráficos (Pandas)
           │
           └──▶ Navegação por páginas
```

---

## 💡 Princípios Visuais

```
╔══════════════════════════════════════════════╗
║          PRINCÍPIOS DEVOPS                    ║
╠══════════════════════════════════════════════╣
║                                               ║
║  ⚡ FAIL FAST                                 ║
║     Identifique problemas rapidamente        ║
║     ────────────────────────────────────     ║
║                                               ║
║  📦 STEPS PEQUENOS                            ║
║     Entregas incrementais e gerenciáveis     ║
║     ────────────────────────────────────     ║
║                                               ║
║  📝 LOGS CLAROS                               ║
║     Debugging eficiente e rápido             ║
║     ────────────────────────────────────     ║
║                                               ║
║  📜 PIPELINE É CONTRATO                       ║
║     Acordo do time com o time                ║
║     ────────────────────────────────────     ║
║                                               ║
║  🚨 PIPELINE QUEBRADO = PRIORIDADE MÁXIMA    ║
║     Drop everything e conserte               ║
║                                               ║
╚══════════════════════════════════════════════╝
```

---

## 🎨 Legenda de Cores (UI)

```
┌─────────────────────────────────────┐
│  Cores da Interface                 │
├─────────────────────────────────────┤
│                                     │
│  🔵 Azul (#1f77b4)                  │
│     └─ Headers, links, primário    │
│                                     │
│  🟦 Azul Claro (#e8f4f8)            │
│     └─ Info boxes                  │
│                                     │
│  🟨 Amarelo (#fff3cd)               │
│     └─ Warning boxes               │
│                                     │
│  🟩 Verde (#d4edda)                 │
│     └─ Success boxes               │
│                                     │
│  ⬜ Cinza (#f0f2f6)                 │
│     └─ Background secundário       │
│                                     │
└─────────────────────────────────────┘
```

---

**🎨 Este guia visual complementa a documentação escrita com representações gráficas dos conceitos!**

