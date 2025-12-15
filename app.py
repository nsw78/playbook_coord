import streamlit as st
from datetime import datetime

# Configuração da página
st.set_page_config(
    page_title="Playbook DevOps",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS customizado
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .section-header {
        font-size: 1.8rem;
        font-weight: bold;
        color: #2c3e50;
        border-bottom: 3px solid #1f77b4;
        padding-bottom: 0.5rem;
        margin-top: 2rem;
    }
    .info-box {
        background-color: #e8f4f8;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
        margin: 1rem 0;
    }
    .warning-box {
        background-color: #fff3cd;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #ffc107;
        margin: 1rem 0;
    }
    .success-box {
        background-color: #d4edda;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #28a745;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar para navegação
st.sidebar.title("📋 Navegação")
page = st.sidebar.radio(
    "Selecione uma seção:",
    [
        "🏠 Início",
        "📊 Estrutura Kanban",
        "✅ DoR & DoD",
        "🔄 Rotinas",
        "🌿 Branches & Pipeline",
        "📝 Decisões Técnicas (ADR)",
        "📈 Métricas",
        "👤 Checklist do Coordenador"
    ]
)

# Página Inicial
if page == "🏠 Início":
    st.markdown('<div class="main-header">🚀 Playbook de Coordenação DevOps</div>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
    <strong>Este playbook foi criado para times pequenos de DevOps (2–4 pessoas)</strong>, 
    com foco em <strong>fluxo contínuo, estabilidade e automação</strong>, 
    usando <strong>Jira Kanban</strong> e <strong>Bitbucket Pipelines</strong>.
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("### 🎯 Objetivos")
        st.markdown("""
        - ✅ Criar previsibilidade de entrega
        - 🛡️ Reduzir riscos operacionais
        - 📏 Padronizar decisões técnicas
        - 🔧 Garantir pipelines confiáveis
        - 📈 Escalar maturidade DevOps
        """)
    
    with col2:
        st.markdown("### 🔑 Princípios")
        st.markdown("""
        - **Fail fast**
        - **Steps pequenos**
        - **Logs claros**
        - **Pipeline é contrato**
        - **Pipeline quebrado = prioridade máxima**
        """)
    
    with col3:
        st.markdown("### 📊 Métricas Chave")
        st.markdown("""
        - ⏱️ Lead Time
        - ❌ Taxa de falha do pipeline
        - 🔧 MTTR
        - 🚀 Deploys por semana
        """)
    
    st.markdown("---")
    st.info("👈 Use o menu lateral para navegar entre as seções do playbook")

# Página Kanban
elif page == "📊 Estrutura Kanban":
    st.markdown('<div class="section-header">📊 Estrutura de Kanban (Jira)</div>', unsafe_allow_html=True)
    
    st.markdown("### 🔄 Colunas do Board")
    
    col1, col2, col3, col4, col5, col6 = st.columns(6)
    columns = ["Backlog", "Ready", "In Progress", "Code Review", "Pipeline/Deploy", "Done"]
    
    for idx, (col, name) in enumerate(zip([col1, col2, col3, col4, col5, col6], columns)):
        with col:
            st.markdown(f"**{idx + 1}. {name}**")
    
    st.markdown("---")
    
    st.markdown("### 🚦 WIP Limits (obrigatórios)")
    
    st.markdown("""
    <div class="warning-box">
    <strong>⚠️ Regra de Ouro:</strong> Se o WIP estourar, <strong>ninguém começa coisa nova</strong>.
    </div>
    """, unsafe_allow_html=True)
    
    wip_data = {
        "Coluna": ["In Progress", "Code Review", "Pipeline/Deploy"],
        "WIP Limit": ["2 / pessoa", "2", "2"]
    }
    
    st.table(wip_data)
    
    st.markdown("---")
    
    st.markdown("### 💡 Boas Práticas")
    st.markdown("""
    - 📌 Mantenha o board sempre atualizado
    - 🔄 Mova os cards assim que mudar de status
    - 👥 Respeite os limites de WIP
    - 🚨 Bloqueios devem ser sinalizados imediatamente
    - 📊 Revise o board diariamente
    """)

# Página DoR & DoD
elif page == "✅ DoR & DoD":
    st.markdown('<div class="section-header">✅ Definition of Ready & Definition of Done</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📋 Definition of Ready (DoR)")
        st.markdown("""
        <div class="info-box">
        Um card <strong>só pode sair de Backlog → Ready</strong> se atender todos os critérios:
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("#### Checklist DoR:")
        dor_objetivo = st.checkbox("✅ Objetivo técnico claro", key="dor1")
        dor_impacto = st.checkbox("✅ Impacto identificado (infra, app, segurança)", key="dor2")
        dor_criterio = st.checkbox("✅ Critério de sucesso definido", key="dor3")
        dor_rollback = st.checkbox("✅ Estratégia de rollback (mesmo que simples)", key="dor4")
        
        if all([dor_objetivo, dor_impacto, dor_criterio, dor_rollback]):
            st.markdown("""
            <div class="success-box">
            🎉 <strong>Card pronto para Ready!</strong>
            </div>
            """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("### ✅ Definition of Done (DoD)")
        st.markdown("""
        <div class="info-box">
        Um card <strong>só pode ir para Done</strong> se atender todos os critérios:
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("#### Checklist DoD:")
        dod_pipeline = st.checkbox("✅ Pipeline executado com sucesso", key="dod1")
        dod_version = st.checkbox("✅ Código versionado", key="dod2")
        dod_infra = st.checkbox("✅ Infra validada (Terraform plan/apply ou equivalente)", key="dod3")
        dod_observ = st.checkbox("✅ Observabilidade mínima (log, métrica ou alerta)", key="dod4")
        dod_doc = st.checkbox("✅ Documentação curta atualizada", key="dod5")
        
        if all([dod_pipeline, dod_version, dod_infra, dod_observ, dod_doc]):
            st.markdown("""
            <div class="success-box">
            🎉 <strong>Card pode ir para Done!</strong>
            </div>
            """, unsafe_allow_html=True)

# Página Rotinas
elif page == "🔄 Rotinas":
    st.markdown('<div class="section-header">🔄 Rotina de Coordenação</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📅 Check-in Diário (10 min)")
        st.markdown("""
        <div class="info-box">
        <strong>Objetivo:</strong> Identificar bloqueios rapidamente
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("#### Perguntas Padrão:")
        st.markdown("1. ❓ **Existe bloqueio técnico?**")
        bloqueio = st.radio("", ["Não", "Sim"], key="bloqueio", horizontal=True)
        if bloqueio == "Sim":
            st.text_area("Descreva o bloqueio:", key="desc_bloqueio")
        
        st.markdown("2. ⚠️ **Algum risco para produção?**")
        risco = st.radio("", ["Não", "Sim"], key="risco", horizontal=True)
        if risco == "Sim":
            st.text_area("Descreva o risco:", key="desc_risco")
        
        st.markdown("3. 🔧 **Pipeline falhou?**")
        pipeline_falha = st.radio("", ["Não", "Sim"], key="pipeline", horizontal=True)
        if pipeline_falha == "Sim":
            st.text_area("Qual pipeline e por quê?", key="desc_pipeline")
        
        if bloqueio == "Não" and risco == "Não" and pipeline_falha == "Não":
            st.markdown("""
            <div class="success-box">
            ✅ <strong>Sem bloqueios = reunião encerrada!</strong>
            </div>
            """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("### 👥 1:1 Técnico (quinzenal)")
        st.markdown("""
        <div class="info-box">
        <strong>Objetivo:</strong> Evolução técnica e feedback do time
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("#### Agenda Sugerida:")
        st.markdown("""
        - 🔧 **Dificuldades técnicas recentes**
          - Quais foram os maiores desafios?
          - O que poderia ter sido melhor?
        
        - 🚧 **Gargalos do fluxo**
          - Onde o trabalho está travando?
          - O que está gerando retrabalho?
        
        - 📚 **Evolução técnica desejada**
          - Quais tecnologias quer aprender?
          - Que tipo de problema quer resolver?
        """)
        
        st.markdown("---")
        st.markdown("#### 📝 Notas do 1:1")
        st.text_area("Registre os pontos principais da conversa:", height=150, key="notas_1on1")

# Página Branches & Pipeline
elif page == "🌿 Branches & Pipeline":
    st.markdown('<div class="section-header">🌿 Padrão de Branches & Pipeline</div>', unsafe_allow_html=True)
    
    tab1, tab2 = st.tabs(["🌿 Estratégia de Branches", "⚙️ Pipeline Padrão"])
    
    with tab1:
        st.markdown("### 🌳 Estrutura de Branches")
        
        col1, col2 = st.columns([1, 2])
        
        with col1:
            st.markdown("""
            - `main` → 🚀 **Produção**
            - `release/*` → 📦 **Releases controlados**
            - `feature/*` → ✨ **Novas funcionalidades**
            - `hotfix/*` → 🔥 **Correções urgentes**
            """)
        
        with col2:
            st.markdown("### 📜 Regras")
            st.markdown("""
            <div class="warning-box">
            <strong>🔒 Merge em `main` exige pipeline verde</strong><br>
            <strong>🔥 Hotfix pode pular etapas não críticas</strong>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        st.markdown("### 🔄 Fluxo de Trabalho")
        st.code("""
1. Criar feature branch a partir de main
   git checkout -b feature/nova-funcionalidade

2. Desenvolver e commitar
   git add .
   git commit -m "feat: adiciona nova funcionalidade"

3. Push e abrir PR
   git push origin feature/nova-funcionalidade

4. Aguardar pipeline verde e code review

5. Merge para main
        """, language="bash")
    
    with tab2:
        st.markdown("### ⚙️ Etapas do Pipeline")
        
        col1, col2, col3, col4, col5 = st.columns(5)
        stages = ["1️⃣ Lint", "2️⃣ Test", "3️⃣ Build", "4️⃣ Security Scan", "5️⃣ Deploy"]
        
        for col, stage in zip([col1, col2, col3, col4, col5], stages):
            with col:
                st.markdown(f"**{stage}**")
        
        st.markdown("---")
        
        st.markdown("### 📄 Exemplo: bitbucket-pipelines.yml")
        st.code("""image: atlassian/default-image:4

pipelines:
  branches:
    feature/*:
      - step:
          name: Lint & Test
          script:
            - npm ci
            - npm run lint
            - npm test

    main:
      - step:
          name: Build
          script:
            - docker build -t app:latest .

      - step:
          name: Security Scan
          script:
            - trivy image app:latest

      - step:
          name: Deploy
          trigger: manual
          script:
            - kubectl apply -f k8s/
            - kubectl rollout status deployment/app
        """, language="yaml")
        
        st.markdown("---")
        st.markdown("### 🎯 Princípios de Pipeline")
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            - ⚡ **Fail fast** - Falhe rapidamente
            - 📦 **Steps pequenos** - Etapas granulares
            """)
        with col2:
            st.markdown("""
            - 📝 **Logs claros** - Facilite o debug
            - 📜 **Pipeline é contrato** - Do time
            """)
        
        st.markdown("""
        <div class="warning-box">
        <strong>🚨 Pipeline quebrado = prioridade máxima</strong>
        </div>
        """, unsafe_allow_html=True)

# Página ADR
elif page == "📝 Decisões Técnicas (ADR)":
    st.markdown('<div class="section-header">📝 Decisões Técnicas (ADR Leve)</div>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
    <strong>ADR (Architecture Decision Record)</strong> é um registro leve de decisões técnicas importantes.
    Mantenha em <code>docs/engineering-decisions.md</code>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### ✍️ Criar Nova Decisão")
    
    with st.form("adr_form"):
        titulo = st.text_input("Título da Decisão", placeholder="Ex: Uso de Bitbucket Pipelines")
        
        contexto = st.text_area(
            "Contexto",
            placeholder="Por que essa decisão foi necessária? Qual era o problema?",
            height=100
        )
        
        decisao = st.text_area(
            "Decisão",
            placeholder="O que foi decidido?",
            height=100
        )
        
        consequencia = st.text_area(
            "Consequências",
            placeholder="Quais são os impactos e trade-offs desta decisão?",
            height=100
        )
        
        data_decisao = st.date_input("Data da Decisão", value=datetime.now())
        
        submitted = st.form_submit_button("📝 Gerar ADR")
        
        if submitted and titulo and contexto and decisao and consequencia:
            st.markdown("---")
            st.markdown("### 📄 ADR Gerado")
            
            adr_content = f"""## Decisão: {titulo}

**Data:** {data_decisao.strftime('%d/%m/%Y')}

**Contexto:**
{contexto}

**Decisão:**
{decisao}

**Consequências:**
{consequencia}

---
"""
            
            st.code(adr_content, language="markdown")
            
            st.download_button(
                label="⬇️ Baixar ADR",
                data=adr_content,
                file_name=f"adr-{titulo.lower().replace(' ', '-')}.md",
                mime="text/markdown"
            )
    
    st.markdown("---")
    st.markdown("### 📚 Exemplo de ADR")
    st.code("""## Decisão: Uso de Bitbucket Pipelines

**Data:** 15/12/2025

**Contexto:**
Jenkins estava complexo e instável. A manutenção tomava 
muito tempo e tínhamos problemas frequentes com plugins.

**Decisão:**
Migrar para Bitbucket Pipelines para CI/CD.

**Consequências:**
+ Pipelines versionados no repositório
+ Menos infraestrutura para manter
+ Melhor integração com Bitbucket
- Menos flexibilidade que Jenkins
- Curva de aprendizado inicial

---
    """, language="markdown")

# Página Métricas
elif page == "📈 Métricas":
    st.markdown('<div class="section-header">📈 Métricas que Importam</div>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
    <strong>Propósito das métricas:</strong> Melhorar o sistema, <strong>nunca punir pessoas</strong>
    </div>
    """, unsafe_allow_html=True)
    
    # Métricas principais
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("⏱️ Lead Time Médio", "3.2 dias", "-0.5 dias")
    
    with col2:
        st.metric("❌ Taxa de Falha Pipeline", "8%", "-2%")
    
    with col3:
        st.metric("🔧 MTTR", "45 min", "-10 min")
    
    with col4:
        st.metric("🚀 Deploys/Semana", "12", "+3")
    
    st.markdown("---")
    
    # Formulário para inserir métricas
    st.markdown("### 📊 Registrar Métricas da Sprint")
    
    col1, col2 = st.columns(2)
    
    with col1:
        lead_time = st.number_input("Lead Time (Ready → Done) em dias", min_value=0.0, value=3.2, step=0.1)
        taxa_falha = st.slider("Taxa de Falha do Pipeline (%)", 0, 100, 8)
    
    with col2:
        mttr = st.number_input("MTTR em minutos", min_value=0, value=45, step=5)
        deploys = st.number_input("Deploys na Semana", min_value=0, value=12, step=1)
    
    if st.button("💾 Salvar Métricas"):
        st.success("✅ Métricas salvas com sucesso!")
    
    st.markdown("---")
    
    # Gráficos de exemplo
    st.markdown("### 📈 Visualizações")
    
    import pandas as pd
    import numpy as np
    
    # Dados de exemplo
    dates = pd.date_range(start="2025-11-01", end="2025-12-15", freq="W")
    
    tab1, tab2, tab3 = st.tabs(["Lead Time", "Taxa de Falha", "Deploys"])
    
    with tab1:
        lead_time_data = pd.DataFrame({
            "Data": dates,
            "Lead Time (dias)": [4.5, 4.2, 3.8, 3.5, 3.2, 3.0, 2.8]
        })
        st.line_chart(lead_time_data.set_index("Data"))
    
    with tab2:
        falha_data = pd.DataFrame({
            "Data": dates,
            "Taxa de Falha (%)": [15, 12, 10, 9, 8, 7, 8]
        })
        st.line_chart(falha_data.set_index("Data"))
    
    with tab3:
        deploy_data = pd.DataFrame({
            "Data": dates,
            "Deploys": [5, 7, 9, 10, 12, 14, 12]
        })
        st.bar_chart(deploy_data.set_index("Data"))

# Página Checklist do Coordenador
elif page == "👤 Checklist do Coordenador":
    st.markdown('<div class="section-header">👤 Responsabilidade do Coordenador DevOps</div>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
    <strong>Seu sucesso é o time entregando sem caos.</strong>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 🎯 Você é responsável por:")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        - 🚧 **Remover bloqueios**
          - Identificar impedimentos
          - Escalar quando necessário
          - Facilitar decisões
        
        - 🔧 **Garantir qualidade do pipeline**
          - Pipelines confiáveis
          - Feedback rápido
          - Automação contínua
        """)
    
    with col2:
        st.markdown("""
        - 🔄 **Manter fluxo saudável**
          - Respeitar WIP limits
          - Balancear carga
          - Evitar gargalos
        
        - 🛡️ **Reduzir risco operacional**
          - Rollback plans
          - Monitoramento
          - Documentação
        """)
    
    st.markdown("---")
    
    st.markdown("### ✅ Checklist Final do Playbook")
    
    check1 = st.checkbox("📊 Kanban configurado com WIP limits")
    check2 = st.checkbox("⚙️ Pipeline confiável e documentado")
    check3 = st.checkbox("🚀 Deploy visível e rastreável")
    check4 = st.checkbox("📝 Decisões documentadas (ADR)")
    check5 = st.checkbox("🛡️ Produção estável e monitorada")
    
    if all([check1, check2, check3, check4, check5]):
        st.balloons()
        st.markdown("""
        <div class="success-box">
        <h3>🎉 Parabéns! Playbook Completo!</h3>
        <p>Seu time DevOps está seguindo todas as práticas recomendadas.</p>
        </div>
        """, unsafe_allow_html=True)
    
    progress = sum([check1, check2, check3, check4, check5]) / 5
    st.progress(progress)
    st.markdown(f"**Progresso:** {int(progress * 100)}% completo")

# Footer
st.sidebar.markdown("---")
st.sidebar.markdown("### 📚 Sobre")
st.sidebar.info("""
**Playbook DevOps v1.0**

Criado para times pequenos de DevOps (2-4 pessoas) com foco em fluxo contínuo e estabilidade.

💡 Use este app como referência diária para suas operações DevOps.
""")

