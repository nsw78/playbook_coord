# 📝 Engineering Decisions

Este arquivo registra as decisões técnicas importantes do time (ADRs - Architecture Decision Records).

---

## Decisão: Uso de Bitbucket Pipelines

**Data:** 15/12/2025

**Contexto:**
Jenkins estava complexo e instável. A manutenção tomava muito tempo da equipe e tínhamos problemas frequentes com plugins desatualizados e conflitos de versão. O servidor Jenkins também apresentava problemas de performance.

**Decisão:**
Migrar completamente para Bitbucket Pipelines como solução de CI/CD.

**Consequências:**
- ✅ Pipelines versionados no repositório (infrastructure as code)
- ✅ Menos infraestrutura para manter
- ✅ Melhor integração nativa com Bitbucket
- ✅ Configuração mais simples e declarativa
- ❌ Menos flexibilidade que Jenkins para casos complexos
- ❌ Curva de aprendizado inicial para a equipe
- ❌ Dependência de um único vendor (Atlassian)

---

## Decisão: Adoção do Kanban com WIP Limits

**Data:** 01/12/2025

**Contexto:**
O time estava trabalhando em muitas tarefas simultaneamente, resultando em baixa taxa de conclusão e falta de foco. Cards ficavam presos em Code Review por dias.

**Decisão:**
Implementar Kanban rigoroso com WIP limits:
- In Progress: 2 cards por pessoa
- Code Review: 2 cards no total
- Pipeline/Deploy: 2 cards no total

**Consequências:**
- ✅ Maior foco nas tarefas em andamento
- ✅ Redução do lead time
- ✅ Identificação mais rápida de bloqueios
- ✅ Melhor visibilidade do fluxo de trabalho
- ❌ Necessidade de disciplina do time
- ❌ Possíveis frustrações iniciais com os limites

---

## Decisão: Definition of Done inclui Observabilidade

**Data:** 20/11/2025

**Contexto:**
Várias funcionalidades foram deployadas sem logs adequados ou métricas, dificultando troubleshooting em produção. Incidentes demoravam muito para serem diagnosticados.

**Decisão:**
Incluir "Observabilidade mínima (log, métrica ou alerta)" como critério obrigatório na Definition of Done.

**Consequências:**
- ✅ Melhor capacidade de debugging em produção
- ✅ Redução do MTTR (Mean Time To Recovery)
- ✅ Proatividade na detecção de problemas
- ❌ Pequeno aumento no tempo de desenvolvimento inicial
- ❌ Necessidade de definir padrões de observabilidade

---

## Template para Novas Decisões

```markdown
## Decisão: [Título da Decisão]

**Data:** DD/MM/AAAA

**Contexto:**
[Por que essa decisão foi necessária? Qual era o problema ou situação?]

**Decisão:**
[O que foi decidido? Seja específico.]

**Consequências:**
- ✅ [Benefícios esperados]
- ✅ [Mais benefícios]
- ❌ [Trade-offs ou desvantagens]
- ❌ [Riscos]

---
```

## Como Usar Este Arquivo

1. **Quando criar um ADR?**
   - Mudanças significativas na arquitetura
   - Escolha de novas tecnologias
   - Mudanças em processos importantes
   - Decisões que afetam todo o time

2. **Como escrever um bom ADR?**
   - Seja conciso mas completo
   - Explique o contexto claramente
   - Liste prós e contras honestamente
   - Pense nas pessoas que lerão isso no futuro

3. **Revisão de ADRs**
   - ADRs não são imutáveis
   - Podem ser revisados em retrospectivas
   - Se uma decisão mudou, adicione um novo ADR
   - Não delete ADRs antigos, mantenha o histórico

---

**💡 Dica:** Use o gerador de ADR na aplicação Streamlit para criar novos registros facilmente!

