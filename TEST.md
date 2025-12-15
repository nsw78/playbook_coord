# 🧪 Testes da Aplicação

Guia para testar todas as funcionalidades da aplicação Playbook DevOps.

## ✅ Checklist de Testes

### 1. Instalação e Execução

- [ ] Instalar dependências: `pip install -r requirements.txt`
- [ ] Executar aplicação: `streamlit run app.py`
- [ ] Verificar se abre em `http://localhost:8501`
- [ ] Verificar se não há erros no console

### 2. Página Inicial (🏠 Início)

- [ ] Layout está organizado em 3 colunas
- [ ] Objetivos estão listados
- [ ] Princípios estão visíveis
- [ ] Métricas chave estão exibidas
- [ ] Box azul de informação está visível
- [ ] Navegação lateral está funcionando

### 3. Estrutura Kanban (📊)

- [ ] 6 colunas do board estão visíveis
- [ ] Tabela de WIP Limits está exibida corretamente
- [ ] Warning box amarelo com regra de ouro está visível
- [ ] Boas práticas estão listadas

### 4. DoR & DoD (✅)

#### Definition of Ready
- [ ] 4 checkboxes estão funcionando
- [ ] Marcar todos os checkboxes mostra mensagem de sucesso verde
- [ ] Desmarcar checkbox remove mensagem de sucesso

#### Definition of Done
- [ ] 5 checkboxes estão funcionando
- [ ] Marcar todos os checkboxes mostra mensagem de sucesso verde
- [ ] Checkboxes mantêm estado independente do DoR

### 5. Rotinas (🔄)

#### Check-in Diário
- [ ] 3 perguntas com radio buttons funcionando
- [ ] Selecionar "Sim" mostra campo de texto
- [ ] Selecionar "Não" em todas mostra mensagem de sucesso
- [ ] Text areas para descrição aparecem corretamente

#### 1:1 Técnico
- [ ] Agenda sugerida está visível
- [ ] Text area para notas está funcionando
- [ ] Texto pode ser digitado e mantém estado

### 6. Branches & Pipeline (🌿)

#### Tab: Estratégia de Branches
- [ ] 4 tipos de branches listados
- [ ] Regras destacadas em warning box
- [ ] Exemplo de código bash está visível
- [ ] Code block está formatado corretamente

#### Tab: Pipeline Padrão
- [ ] 5 etapas do pipeline visíveis
- [ ] Exemplo YAML está exibido
- [ ] Princípios de pipeline listados
- [ ] Warning box de pipeline quebrado está visível

### 7. Decisões Técnicas - ADR (📝)

- [ ] Formulário com 4 campos está visível
- [ ] Campo de título aceita texto
- [ ] 3 text areas aceitam texto
- [ ] Date picker está funcionando
- [ ] Botão "Gerar ADR" funciona
- [ ] ADR gerado é exibido em formato markdown
- [ ] Botão de download aparece
- [ ] Download gera arquivo .md correto
- [ ] Exemplo de ADR está visível abaixo

### 8. Métricas (📈)

#### Cards de Métricas
- [ ] 4 metrics cards são exibidos
- [ ] Valores e deltas são mostrados
- [ ] Cards têm cores/ícones apropriados

#### Formulário de Registro
- [ ] 2 colunas com inputs funcionam
- [ ] Number input para Lead Time aceita decimais
- [ ] Slider para Taxa de Falha funciona (0-100)
- [ ] Number input para MTTR aceita inteiros
- [ ] Number input para Deploys funciona
- [ ] Botão "Salvar Métricas" funciona
- [ ] Mensagem de sucesso aparece ao salvar

#### Visualizações (Gráficos)
- [ ] 3 tabs estão visíveis (Lead Time, Taxa de Falha, Deploys)
- [ ] Tab Lead Time mostra gráfico de linha
- [ ] Tab Taxa de Falha mostra gráfico de linha
- [ ] Tab Deploys mostra gráfico de barras
- [ ] Gráficos são interativos (hover funciona)

### 9. Checklist do Coordenador (👤)

- [ ] Responsabilidades listadas em 2 colunas
- [ ] 5 checkboxes do checklist final funcionam
- [ ] Marcar todos mostra balloons 🎈
- [ ] Mensagem de parabéns aparece
- [ ] Barra de progresso atualiza corretamente
- [ ] Percentual de progresso é calculado

### 10. Navegação e UI

- [ ] Menu lateral funciona
- [ ] Todas as 8 páginas são acessíveis
- [ ] Mudança de página é instantânea
- [ ] Estado dos componentes é mantido ao voltar
- [ ] Sidebar "Sobre" está visível
- [ ] Versão está indicada (v1.0)

### 11. Responsividade

- [ ] Layout funciona em tela cheia
- [ ] Colunas se ajustam adequadamente
- [ ] Texto é legível
- [ ] Não há overflow horizontal

### 12. Estilos CSS

- [ ] Headers principais estão estilizados (azul)
- [ ] Info boxes (azul) aparecem corretamente
- [ ] Warning boxes (amarelo) aparecem corretamente
- [ ] Success boxes (verde) aparecem corretamente
- [ ] Code blocks têm syntax highlighting

## 🐛 Problemas Conhecidos

Nenhum no momento.

## 📝 Notas de Teste

### Ambiente de Teste
- **OS**: Windows/Linux/Mac
- **Python**: 3.x
- **Browser**: Chrome/Firefox/Edge
- **Data do Teste**: ___/___/______

### Resultados

**Testes Passados**: ___/50

**Testes Falhados**: ___

**Bugs Encontrados**: 

```
[Liste aqui bugs encontrados durante o teste]
```

### Observações

```
[Adicione observações gerais sobre a aplicação]
```

## 🚀 Teste Rápido (5 minutos)

Se você tem pouco tempo, teste apenas:

1. ✅ Aplicação inicia sem erros
2. ✅ Todas as páginas do menu são acessíveis
3. ✅ Checkboxes de DoR/DoD funcionam
4. ✅ Formulário de ADR gera markdown
5. ✅ Gráficos de métricas são exibidos

## 📞 Reportar Problemas

Se encontrar bugs:

1. Descreva o problema
2. Informe passos para reproduzir
3. Inclua screenshot se possível
4. Informe versão do Python e OS

---

**Última atualização**: 15/12/2025

