# 📁 Estrutura do Projeto

Documentação completa da organização de arquivos e pastas do projeto.

## 🌳 Árvore de Diretórios

```
playbook-coordenacao/
│
├── 📄 app.py                          # Aplicação principal Streamlit
├── 📄 requirements.txt                # Dependências Python
├── 📄 README.md                       # Documentação principal
├── 📄 QUICKSTART.md                   # Guia rápido de início
├── 📄 TEST.md                         # Guia de testes
├── 📄 ESTRUTURA_PROJETO.md           # Este arquivo
│
├── 🚀 run.bat                         # Script de execução (Windows)
├── 🚀 run.sh                          # Script de execução (Linux/Mac)
│
├── 🔧 .gitignore                      # Arquivos ignorados pelo Git
│
├── 📂 .streamlit/                     # Configurações do Streamlit
│   └── config.toml                    # Tema e configurações
│
├── 📂 docs/                           # Documentação
│   └── engineering-decisions.md       # ADRs (Architecture Decision Records)
│
└── 📂 examples/                       # Exemplos de uso
    ├── bitbucket-pipelines.yml        # Exemplo de pipeline CI/CD
    └── kanban-board-example.md        # Exemplo de board Kanban
```

## 📄 Descrição dos Arquivos

### Arquivos Principais

#### `app.py`
**Tamanho**: ~800 linhas  
**Descrição**: Aplicação Streamlit completa com todas as funcionalidades.

**Estrutura interna**:
- Configuração da página e CSS customizado
- Navegação sidebar com 8 seções
- Implementação de cada página:
  - 🏠 Início
  - 📊 Estrutura Kanban
  - ✅ DoR & DoD
  - 🔄 Rotinas
  - 🌿 Branches & Pipeline
  - 📝 Decisões Técnicas (ADR)
  - 📈 Métricas
  - 👤 Checklist do Coordenador

**Tecnologias usadas**:
- `streamlit` - Framework web
- `pandas` - Manipulação de dados
- `datetime` - Gerenciamento de datas

---

#### `requirements.txt`
**Descrição**: Lista de dependências Python necessárias.

```txt
streamlit==1.29.0
pandas==2.1.4
numpy==1.26.2
plotly==5.18.0
```

**Instalação**: `pip install -r requirements.txt`

---

#### `README.md`
**Descrição**: Documentação principal do projeto.

**Conteúdo**:
- Características do playbook
- Instruções de instalação
- Como usar a aplicação
- Objetivos e princípios
- Estrutura Kanban
- Métricas importantes
- Padrões de branches
- Customização
- Recursos adicionais

---

#### `QUICKSTART.md`
**Descrição**: Guia rápido para começar em 5 minutos.

**Conteúdo**:
- Instalação rápida
- Uso diário (check-ins, validações, ADRs)
- Fluxo de trabalho típico
- Gestão de emergências
- WIP Limits
- Dicas práticas

---

### Scripts de Execução

#### `run.bat` (Windows)
**Descrição**: Script automatizado para Windows.

**Funcionalidades**:
- Verifica instalação do Python
- Cria ambiente virtual se não existir
- Ativa ambiente virtual
- Instala/atualiza dependências
- Inicia aplicação Streamlit

**Uso**: Duplo clique ou `run.bat` no terminal

---

#### `run.sh` (Linux/Mac)
**Descrição**: Script automatizado para Unix-like.

**Funcionalidades**:
- Mesmas do run.bat
- Compatível com bash

**Uso**: 
```bash
chmod +x run.sh
./run.sh
```

---

### Configuração

#### `.streamlit/config.toml`
**Descrição**: Configurações de tema e servidor Streamlit.

**Configurações**:
- Cores do tema (azul #1f77b4)
- Fonte sans-serif
- Porta 8501
- Configurações de servidor

---

#### `.gitignore`
**Descrição**: Arquivos e pastas ignorados pelo Git.

**Inclui**:
- `__pycache__/`, `*.pyc` (Python)
- `venv/`, `env/` (ambientes virtuais)
- `.vscode/`, `.idea/` (IDEs)
- `.DS_Store` (macOS)
- `*.log` (logs)

---

### Documentação

#### `docs/engineering-decisions.md`
**Descrição**: Registro de decisões técnicas (ADRs).

**Conteúdo**:
- 3 ADRs de exemplo
- Template para novos ADRs
- Guia de como usar
- Boas práticas

**ADRs incluídos**:
1. Uso de Bitbucket Pipelines
2. Adoção do Kanban com WIP Limits
3. Definition of Done inclui Observabilidade

---

### Exemplos

#### `examples/bitbucket-pipelines.yml`
**Descrição**: Exemplo completo de pipeline CI/CD.

**Estrutura**:
- Definitions (steps reutilizáveis)
- Pipelines por branch (feature, main, release)
- Pipeline para pull requests
- Pipeline customizado para hotfix
- Configuração de serviços

**Etapas incluídas**:
- Lint & Test
- Build (Docker)
- Security Scan
- Deploy Staging
- Deploy Production

---

#### `examples/kanban-board-example.md`
**Descrição**: Guia completo de uso do Kanban no Jira.

**Conteúdo**:
- Configuração do board
- Exemplos de cards (Feature, Bug, Infra, Hotfix)
- Métricas de exemplo
- Labels recomendados
- Rotinas com o board
- Sinais de alerta

---

#### `TEST.md`
**Descrição**: Checklist completo de testes da aplicação.

**Conteúdo**:
- 50+ itens de teste
- Cobertura de todas as funcionalidades
- Seção de problemas conhecidos
- Template de notas de teste
- Teste rápido (5 minutos)

---

## 🔧 Arquivos que Serão Gerados

### Durante a Execução

```
playbook-coordenacao/
│
├── 📂 venv/                           # Ambiente virtual Python (criado por run.bat/sh)
│   ├── Scripts/ (Windows)
│   ├── bin/ (Linux/Mac)
│   └── Lib/
│
└── 📂 __pycache__/                    # Cache Python (criado automaticamente)
    └── ...
```

### Pelo Usuário (Opcional)

```
playbook-coordenacao/
│
├── 📂 data/                           # Dados persistentes (opcional)
│   ├── metrics.json
│   └── adrs.json
│
└── 📂 exports/                        # Exportações de relatórios (opcional)
    └── ...
```

## 📊 Estatísticas do Projeto

| Item | Quantidade |
|------|------------|
| Total de Arquivos | 13 |
| Arquivos Python | 1 |
| Arquivos Markdown | 6 |
| Arquivos de Config | 3 |
| Scripts | 2 |
| Exemplos | 2 |
| Linhas de Código (app.py) | ~800 |

## 🎯 Fluxo de Dados

```
┌─────────────┐
│   Usuário   │
└──────┬──────┘
       │
       ▼
┌─────────────────┐
│   app.py        │ ◄──── requirements.txt
│   (Streamlit)   │
└────────┬────────┘
         │
         ├─────► docs/engineering-decisions.md
         │
         ├─────► examples/bitbucket-pipelines.yml
         │
         └─────► examples/kanban-board-example.md
```

## 🔄 Ciclo de Vida

1. **Instalação**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Execução**:
   ```bash
   streamlit run app.py
   # ou
   ./run.sh  # Linux/Mac
   run.bat   # Windows
   ```

3. **Uso**:
   - Navegação pelo menu lateral
   - Interação com checklists
   - Geração de ADRs
   - Visualização de métricas

4. **Customização**:
   - Editar `app.py` para adicionar features
   - Modificar `.streamlit/config.toml` para tema
   - Adicionar novos exemplos em `examples/`

## 📝 Convenções

### Nomenclatura
- **Arquivos Python**: `snake_case.py`
- **Arquivos Markdown**: `SCREAMING_CASE.md` (docs) ou `kebab-case.md` (exemplos)
- **Configuração**: `lowercase.toml`

### Organização
- **Raiz**: Arquivos principais e scripts
- **docs/**: Documentação técnica e ADRs
- **examples/**: Exemplos práticos de uso
- **.streamlit/**: Configurações da aplicação

### Comentários no Código
- Seções principais marcadas com comentários
- Docstrings para funções complexas
- TODOs para melhorias futuras

## 🚀 Próximos Passos (Expansão Futura)

Estrutura proposta para expansão:

```
playbook-coordenacao/
│
├── 📂 src/                            # Código fonte modularizado
│   ├── pages/                         # Páginas separadas
│   ├── components/                    # Componentes reutilizáveis
│   └── utils/                         # Utilitários
│
├── 📂 tests/                          # Testes automatizados
│   └── test_app.py
│
├── 📂 data/                           # Persistência de dados
│   └── database.json
│
└── 📂 assets/                         # Recursos estáticos
    ├── images/
    └── styles/
```

---

**Última atualização**: 15/12/2025  
**Versão**: 1.0

