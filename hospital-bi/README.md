# 🏥 Hospital Inteligente — Sistema BI Multiagente

> Projeto Final — Disciplina de Business Intelligence  
> Arquitetura Multiagente com IA aplicada à gestão hospitalar

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io)

---

## 📋 Sobre o Projeto

Sistema corporativo inteligente baseado em **arquitetura multiagente** para gestão hospitalar em tempo real. Integra dashboards analíticos, base de dados estruturada e 4 agentes de IA especializados que se comunicam e consolidam decisões executivas.

---

## 🤖 Arquitetura Multiagente

| Agente | Especialidade | Função |
|--------|--------------|--------|
| 🩺 **Agente Médico** | Clínica | Analisa sintomas, exames e prioridades clínicas |
| 💰 **Agente Financeiro** | Finanças | Monitora custos, internações e orçamento |
| ⏱️ **Agente Atendimento** | Operações | Analisa filas, tempo de espera e gargalos |
| 👑 **Agente Diretor** | Gestão | Consolida todos os agentes e emite decisão executiva |

---

## 🗄️ Base de Dados

- **Pacientes** — status clínico, especialidade, nível de risco
- **Exames** — tipo, urgência, resultado
- **Filas** — tempo de espera por setor vs meta
- **Internações** — leito, diagnóstico, custo estimado

---

## 📊 KPIs Monitorados

- 👥 Volume de pacientes diários
- ⏱️ Tempo médio de espera vs meta
- 🛏️ Taxa de ocupação de leitos
- 🔬 Exames pendentes
- 💰 Custo operacional diário
- 🚨 Pacientes em estado crítico

---

## 🚀 Como Rodar Localmente

```bash
# 1. Clone o repositório
git clone https://github.com/seu-usuario/hospital-bi.git
cd hospital-bi

# 2. Instale as dependências
pip install -r requirements.txt

# 3. Execute
streamlit run app.py
```

Acesse: **http://localhost:8501**

---

## ☁️ Deploy no Streamlit Cloud (gratuito)

1. Faça fork deste repositório
2. Acesse [share.streamlit.io](https://share.streamlit.io)
3. Clique em **"New app"**
4. Selecione este repositório
5. Main file: `app.py`
6. Clique em **Deploy**

> Para usar IA real (Claude): adicione sua `ANTHROPIC_API_KEY` em **Settings → Secrets** no Streamlit Cloud.

---

## 🔑 Configurar API Key (opcional)

Para ativar análise com **IA real (Claude Sonnet)**:

**Localmente:** cole a key na sidebar do app.

**Streamlit Cloud:** vá em Settings → Secrets e adicione:
```toml
ANTHROPIC_API_KEY = "sk-ant-..."
```

Sem API Key, o sistema funciona normalmente com análises pré-definidas.

---

## 🛠️ Tecnologias

- [Streamlit](https://streamlit.io) — interface web
- [Plotly](https://plotly.com) — gráficos interativos
- [Pandas](https://pandas.pydata.org) — manipulação de dados
- [Anthropic API](https://anthropic.com) — agentes de IA (opcional)

---

## 📁 Estrutura do Projeto

```
hospital-bi/
├── app.py                  # Aplicação principal
├── requirements.txt        # Dependências Python
├── README.md               # Este arquivo
└── .streamlit/
    └── config.toml         # Configurações do Streamlit
```

---

*Projeto Final — Business Intelligence · Sistema Hospitalar Multiagente*
