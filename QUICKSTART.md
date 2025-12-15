# 🚀 Quickstart - Playbook DevOps

Guia rápido para começar a usar a aplicação em 5 minutos.

## ⚡ Instalação Rápida

```bash
# 1. Instale as dependências
pip install -r requirements.txt

# 2. Execute a aplicação
streamlit run app.py
```

A aplicação abrirá em `http://localhost:8501`

## 📋 Uso Diário

### Check-in Diário (Todo dia, 10 min)

1. Acesse a seção **🔄 Rotinas**
2. Responda as 3 perguntas:
   - Existe bloqueio técnico?
   - Algum risco para produção?
   - Pipeline falhou?
3. Se tudo OK, reunião encerrada!

### Validar Cards (Quando necessário)

#### Antes de mover para Ready:
1. Vá para **✅ DoR & DoD**
2. Marque os checkboxes do DoR
3. Só mova se todos estiverem ✅

#### Antes de mover para Done:
1. Vá para **✅ DoR & DoD**
2. Marque os checkboxes do DoD
3. Só mova se todos estiverem ✅

### Registrar Decisão Técnica

1. Acesse **📝 Decisões Técnicas (ADR)**
2. Preencha:
   - Título
   - Contexto (por que?)
   - Decisão (o que?)
   - Consequências (impactos)
3. Clique em "Gerar ADR"
4. Baixe e adicione ao repositório em `docs/`

### Acompanhar Métricas (Semanal)

1. Acesse **📈 Métricas**
2. Registre os dados da semana:
   - Lead Time
   - Taxa de Falha do Pipeline
   - MTTR
   - Número de Deploys
3. Analise as tendências nos gráficos

## 🎯 Fluxo de Trabalho Típico

### 1. Nova Funcionalidade

```bash
# Criar branch
git checkout -b feature/minha-feature

# Desenvolver...
git add .
git commit -m "feat: adiciona funcionalidade X"

# Push
git push origin feature/minha-feature
```

**No Jira:** Mover card de "Ready" → "In Progress"

### 2. Code Review

- Abrir Pull Request no Bitbucket
- Aguardar pipeline verde ✅
- Solicitar code review

**No Jira:** Mover card para "Code Review"

### 3. Deploy

- Merge aprovado
- Pipeline executa automaticamente
- Deploy manual em produção (se configurado)

**No Jira:** Mover card de "Pipeline/Deploy" → "Done"

### 4. Validar DoD

Antes de marcar como Done, verificar:
- ✅ Pipeline OK
- ✅ Código versionado
- ✅ Infra validada
- ✅ Observabilidade configurada
- ✅ Documentação atualizada

## 🚨 Emergências

### Pipeline Quebrado

**Prioridade máxima!** Ninguém faz merge até resolver.

1. Verificar logs no Bitbucket
2. Identificar o commit problemático
3. Corrigir ou reverter
4. Comunicar o time

### Hotfix em Produção

```bash
# Criar branch de hotfix
git checkout -b hotfix/correcao-critica

# Corrigir
git add .
git commit -m "hotfix: corrige problema X"

# Push
git push origin hotfix/correcao-critica
```

⚠️ Hotfix pode pular etapas não críticas do pipeline.

## 📊 WIP Limits - Regra de Ouro

| Coluna | Limite |
|--------|--------|
| In Progress | 2 por pessoa |
| Code Review | 2 total |
| Pipeline/Deploy | 2 total |

**Se estourou o limite:** PARE e ajude a desbloquear!

## 💡 Dicas Rápidas

- 🔴 Pipeline quebrado = drop everything
- 📝 Sempre documente decisões importantes
- 📊 Use métricas para melhorar, não para punir
- 🤝 Code review é momento de aprendizado
- 🚀 Deploy frequente > deploy perfeito

## 🆘 Precisa de Ajuda?

1. Consulte o **README.md** completo
2. Veja exemplos em **docs/engineering-decisions.md**
3. Use a aplicação como referência diária

---

**Lembre-se:** O objetivo é entregar valor com qualidade e previsibilidade! 🎯

