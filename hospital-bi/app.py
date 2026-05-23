"""
╔══════════════════════════════════════════════════════════════╗
║   HOSPITAL INTELIGENTE — SISTEMA BI MULTIAGENTE              ║
║   Projeto Final · Disciplina de Business Intelligence        ║
║   Arquitetura com 4 Agentes de IA                            ║
╚══════════════════════════════════════════════════════════════╝
"""

import os
import time
import requests
import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
from typing import Optional

# ──────────────────────────────────────────────────────────────
#  CONFIGURAÇÃO DA PÁGINA
# ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Hospital Inteligente — BI Multiagente",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ──────────────────────────────────────────────────────────────
#  CSS
# ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
}

/* ── Página ── */
.main { background-color: #f0f4fc; }
.block-container { padding-top: 1.4rem; padding-bottom: 2rem; }

/* ── Header ── */
.hosp-header {
    background: linear-gradient(135deg, #0f2557 0%, #1e3a8a 55%, #1d4ed8 100%);
    border-radius: 16px;
    padding: 22px 32px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 1.6rem;
    box-shadow: 0 6px 24px rgba(15,37,87,0.22);
}
.hosp-header h1 {
    color: white; font-size: 1.45rem; font-weight: 800;
    margin: 0; letter-spacing: -0.3px;
}
.hosp-header p { color: #93c5fd; font-size: 0.82rem; margin: 5px 0 0; }
.live-pill {
    background: rgba(255,255,255,0.12);
    border: 1px solid rgba(255,255,255,0.25);
    border-radius: 20px; padding: 6px 16px;
    color: #e0eaff; font-size: 0.8rem; font-weight: 600;
    white-space: nowrap;
}

/* ── Seção title ── */
.sec-title {
    font-size: 0.74rem; font-weight: 700;
    text-transform: uppercase; letter-spacing: 0.8px;
    color: #1e40af; border-left: 4px solid #3b82f6;
    padding-left: 10px; margin: 1.3rem 0 0.8rem;
}

/* ── Métricas ── */
[data-testid="metric-container"] {
    background: white !important;
    border-radius: 12px !important;
    border: 1px solid #e2e8f0 !important;
    padding: 14px !important;
    box-shadow: 0 1px 4px rgba(0,0,0,0.04);
}
[data-testid="metric-container"] label {
    font-size: 0.78rem !important;
    color: #64748b !important;
    font-weight: 600 !important;
    text-transform: uppercase;
    letter-spacing: 0.3px;
}
[data-testid="stMetricValue"] {
    font-size: 1.9rem !important;
    font-weight: 800 !important;
    color: #0f2557 !important;
}

/* ── Cards de gráfico ── */
[data-testid="stPlotlyChart"] {
    background: white;
    border-radius: 14px;
    border: 1px solid #e2e8f0;
    padding: 4px;
    box-shadow: 0 1px 4px rgba(0,0,0,0.04);
}

/* ── Agentes ── */
.agent-wrap {
    background: white; border-radius: 14px;
    border: 1px solid #e2e8f0;
    padding: 18px 18px 14px;
    height: 100%;
    box-shadow: 0 1px 4px rgba(0,0,0,0.04);
    transition: border-color .2s;
}
.agent-wrap:hover { border-color: #93c5fd; }
.agent-director  { border-color: #7c3aed !important; background: #faf5ff !important; }

.agent-emoji { font-size: 2rem; margin-bottom: 8px; display: block; }
.agent-name  { font-size: 1rem; font-weight: 700; color: #0f172a; }
.agent-role  { font-size: 0.78rem; color: #64748b; margin: 3px 0 12px; }

/* ── Output dos agentes ── */
.out-box {
    border-radius: 12px; padding: 16px 18px;
    margin-bottom: 10px; border-left: 4px solid;
}
.out-med { background: #eff6ff; border-color: #3b82f6; }
.out-fin { background: #f0fdf4; border-color: #22c55e; }
.out-atd { background: #fffbeb; border-color: #f59e0b; }
.out-dir { background: #f5f3ff; border-color: #7c3aed; }

.out-agent-label {
    font-size: 0.76rem; font-weight: 800;
    text-transform: uppercase; letter-spacing: 0.5px; margin-bottom: 6px;
}
.out-med .out-agent-label { color: #1d4ed8; }
.out-fin .out-agent-label { color: #15803d; }
.out-atd .out-agent-label { color: #b45309; }
.out-dir .out-agent-label { color: #6d28d9; }

/* ── Dataframe ── */
[data-testid="stDataFrame"] {
    border-radius: 12px !important;
    border: 1px solid #e2e8f0 !important;
    overflow: hidden;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: #0f2557 !important;
}
[data-testid="stSidebar"] * { color: #e0eaff !important; }
[data-testid="stSidebar"] .stSelectbox label,
[data-testid="stSidebar"] .stRadio label { color: #93c5fd !important; }
[data-testid="stSidebar"] hr { border-color: #1e3a8a !important; }
[data-testid="stSidebar"] h3 { color: white !important; font-weight: 800 !important; }

/* ── Botões ── */
.stButton > button {
    border-radius: 10px !important;
    font-weight: 600 !important;
    font-size: 0.85rem !important;
    transition: all .15s !important;
}
.stButton > button:hover {
    transform: translateY(-1px);
    box-shadow: 0 4px 12px rgba(59,130,246,0.2) !important;
}

/* ── Footer ── */
.footer-bar {
    background: #0f2557; border-radius: 12px;
    padding: 14px 24px; margin-top: 1rem;
    display: flex; justify-content: space-between;
    align-items: center; flex-wrap: wrap; gap: 8px;
}
.footer-bar span { color: #93c5fd; font-size: 0.78rem; }
</style>
""", unsafe_allow_html=True)


# ──────────────────────────────────────────────────────────────
#  BASE DE DADOS
# ──────────────────────────────────────────────────────────────
@st.cache_data
def get_pacientes() -> pd.DataFrame:
    return pd.DataFrame([
        {"ID":"P-0041","Paciente":"Ana Souza",      "Idade":67,"Especialidade":"Cardiologia",  "Status":"Crítico",   "Entrada":"07:14","Risco":9},
        {"ID":"P-0042","Paciente":"João Lima",       "Idade":34,"Especialidade":"Ortopedia",    "Status":"Estável",   "Entrada":"08:02","Risco":3},
        {"ID":"P-0043","Paciente":"Maria Oliveira",  "Idade":52,"Especialidade":"Clínica Geral","Status":"Obs.",      "Entrada":"08:45","Risco":5},
        {"ID":"P-0044","Paciente":"Carlos Ramos",    "Idade":78,"Especialidade":"Neurologia",   "Status":"Internado", "Entrada":"06:30","Risco":8},
        {"ID":"P-0045","Paciente":"Patrícia Neves",  "Idade":29,"Especialidade":"Emergência",   "Status":"Alta",      "Entrada":"09:10","Risco":2},
        {"ID":"P-0046","Paciente":"Lucas Freitas",   "Idade":45,"Especialidade":"Clínica Geral","Status":"Obs.",      "Entrada":"09:25","Risco":4},
        {"ID":"P-0047","Paciente":"Fernanda Costa",  "Idade":61,"Especialidade":"Cirurgia",     "Status":"Crítico",   "Entrada":"06:00","Risco":9},
        {"ID":"P-0048","Paciente":"Roberto Silva",   "Idade":55,"Especialidade":"Cardiologia",  "Status":"Internado", "Entrada":"10:00","Risco":6},
        {"ID":"P-0049","Paciente":"Camila Torres",   "Idade":38,"Especialidade":"Neurologia",   "Status":"Estável",   "Entrada":"10:30","Risco":3},
        {"ID":"P-0050","Paciente":"José Martins",    "Idade":70,"Especialidade":"Clínica Geral","Status":"Obs.",      "Entrada":"11:00","Risco":5},
        {"ID":"P-0051","Paciente":"Sandra Moura",    "Idade":44,"Especialidade":"Emergência",   "Status":"Estável",   "Entrada":"11:30","Risco":3},
        {"ID":"P-0052","Paciente":"Paulo Henrique",  "Idade":63,"Especialidade":"Cirurgia",     "Status":"Internado", "Entrada":"07:00","Risco":7},
    ])

@st.cache_data
def get_exames() -> pd.DataFrame:
    return pd.DataFrame([
        {"ID":"E-0201","Paciente":"Ana Souza",      "Exame":"Ecocardiograma",   "Solicitado":"07:30","Status":"Urgente",       "Resultado":"Pendente",    "Tempo_espera_h":2.5},
        {"ID":"E-0202","Paciente":"Carlos Ramos",   "Exame":"Tomografia",       "Solicitado":"07:00","Status":"Em andamento",  "Resultado":"—",           "Tempo_espera_h":3.0},
        {"ID":"E-0203","Paciente":"João Lima",       "Exame":"Raio-X Joelho",    "Solicitado":"08:15","Status":"Concluído",     "Resultado":"Fratura G1",  "Tempo_espera_h":0.5},
        {"ID":"E-0204","Paciente":"Maria Oliveira",  "Exame":"Hemograma",        "Solicitado":"09:00","Status":"Concluído",     "Resultado":"Normal",      "Tempo_espera_h":0.4},
        {"ID":"E-0205","Paciente":"Lucas Freitas",   "Exame":"Glicemia",         "Solicitado":"09:20","Status":"Em andamento",  "Resultado":"—",           "Tempo_espera_h":1.1},
        {"ID":"E-0206","Paciente":"Fernanda Costa",  "Exame":"Ressonância",      "Solicitado":"06:30","Status":"Urgente",       "Resultado":"Pendente",    "Tempo_espera_h":3.8},
        {"ID":"E-0207","Paciente":"Roberto Silva",   "Exame":"Holter 24h",       "Solicitado":"10:10","Status":"Em andamento",  "Resultado":"—",           "Tempo_espera_h":0.8},
        {"ID":"E-0208","Paciente":"Paulo Henrique",  "Exame":"Ultrassom abd.",   "Solicitado":"08:00","Status":"Concluído",     "Resultado":"Colecistite", "Tempo_espera_h":0.6},
    ])

@st.cache_data
def get_filas() -> pd.DataFrame:
    return pd.DataFrame([
        {"Setor":"Emergência",    "Aguardando":22, "Tempo_Medio":18,  "Meta":20, "Status":"OK"},
        {"Setor":"Clínica Geral", "Aguardando":41, "Tempo_Medio":52,  "Meta":30, "Status":"Crítico"},
        {"Setor":"Laboratório",   "Aguardando":18, "Tempo_Medio":35,  "Meta":30, "Status":"Atenção"},
        {"Setor":"Radiologia",    "Aguardando":9,  "Tempo_Medio":22,  "Meta":25, "Status":"OK"},
        {"Setor":"Cirurgia",      "Aguardando":5,  "Tempo_Medio":120, "Meta":90, "Status":"Atenção"},
        {"Setor":"Neurologia",    "Aguardando":7,  "Tempo_Medio":28,  "Meta":30, "Status":"OK"},
        {"Setor":"Cardiologia",   "Aguardando":12, "Tempo_Medio":40,  "Meta":35, "Status":"Atenção"},
    ])

@st.cache_data
def get_internacoes() -> pd.DataFrame:
    return pd.DataFrame([
        {"Leito":"UTI-03","Paciente":"Carlos Ramos",   "Dias":4,"Diagnostico":"AVC Isquêmico",       "Custo_R$":12400,"Status":"Crítico",   "Setor":"UTI"},
        {"Leito":"ENF-12","Paciente":"Ana Souza",       "Dias":1,"Diagnostico":"IAM",                 "Custo_R$":3200, "Status":"Internado", "Setor":"Enfermaria"},
        {"Leito":"ENF-07","Paciente":"Pedro Alves",     "Dias":6,"Diagnostico":"Pneumonia",           "Custo_R$":7800, "Status":"Estável",   "Setor":"Enfermaria"},
        {"Leito":"UTI-01","Paciente":"Fernanda Costa",  "Dias":2,"Diagnostico":"Trauma Múltiplo",     "Custo_R$":9100, "Status":"Crítico",   "Setor":"UTI"},
        {"Leito":"ENF-20","Paciente":"José Martins",    "Dias":3,"Diagnostico":"Diabetes descomp.",   "Custo_R$":4500, "Status":"Obs.",       "Setor":"Enfermaria"},
        {"Leito":"ENF-05","Paciente":"Paulo Henrique",  "Dias":2,"Diagnostico":"Colecistite aguda",   "Custo_R$":5600, "Status":"Internado", "Setor":"Enfermaria"},
        {"Leito":"UTI-02","Paciente":"Roberto Silva",   "Dias":1,"Diagnostico":"Arritmia grave",      "Custo_R$":6200, "Status":"Crítico",   "Setor":"UTI"},
    ])

@st.cache_data
def get_atendimentos_semana() -> pd.DataFrame:
    dias = ["Seg","Ter","Qua","Qui","Sex","Sáb","Dom"]
    return pd.DataFrame({
        "Dia":          dias,
        "Clínica Geral":[48,52,45,61,55,38,29],
        "Emergência":   [32,28,35,30,27,41,38],
        "Cirurgia":     [12,15,10,14,18,8,5],
        "Cardiologia":  [18,20,17,22,19,12,9],
        "Neurologia":   [10,12,9,11,14,7,6],
    })

@st.cache_data
def get_custos_mensais() -> pd.DataFrame:
    meses = ["Jan","Fev","Mar","Abr","Mai","Jun","Jul","Ago","Set","Out","Nov","Dez"]
    np.random.seed(42)
    base = 130_000
    return pd.DataFrame({
        "Mês":    meses,
        "Custo":  [base + np.random.randint(-10_000, 20_000) for _ in meses],
        "Meta":   [145_000] * 12,
        "Pessoal":[int((base + np.random.randint(-5000,10000))*0.48) for _ in meses],
        "Medic":  [int((base + np.random.randint(-3000,8000))*0.22) for _ in meses],
    })


# ──────────────────────────────────────────────────────────────
#  RESPOSTAS PRÉ-DEFINIDAS DOS AGENTES
# ──────────────────────────────────────────────────────────────
RESPOSTAS = {
    "medico": """
### 🩺 Análise Clínica — Agente Médico

**📋 Situação atual (247 pacientes):**
- **18 pacientes críticos** — aumento de +4 nas últimas 6 horas
- UTI com **100% de ocupação** (UTI-01, UTI-02 e UTI-03)

---

**🚨 Prioridades imediatas:**

1. **Ana Souza (P-0041) — IAM confirmado**
   - Ecocardiograma (E-0201) pendente há **2,5 horas** → risco de deterioração cardíaca
   - ✅ **Ação: acionar cardiologista de plantão imediatamente**

2. **Fernanda Costa (P-0047) — Trauma Múltiplo**
   - Ressonância (E-0206) urgente pendente há **3,8 horas**
   - ✅ **Ação: liberar sala de ressonância prioritariamente**

3. **Carlos Ramos (P-0044) — AVC Isquêmico**
   - 4 dias em UTI-03, tomografia em andamento
   - ✅ **Ação: monitorar evolução neurológica a cada 2h**

4. **Roberto Silva (P-0048) — Arritmia grave (UTI-02)**
   - 1 dia de internação, Holter em andamento
   - ✅ **Ação: avaliar cardioversão se Holter confirmar FA**

---

**✅ Situação controlada:**
- João Lima: fratura G1 confirmada, aguarda ortopedia
- Maria Oliveira e Lucas Freitas: exames normais, possível alta hoje
- Paulo Henrique: colecistite confirmada, aguarda cirurgia eletiva

**→ Encaminhado ao Agente Diretor:** Protocolo crítico para E-0201 e E-0206.
""",

    "financeiro": """
### 💰 Análise Financeira — Agente Financeiro

**📊 Resumo financeiro do dia:**
- Custo diário: **R$ 142.000** *(3% abaixo da meta de R$ 145.000)* ✅
- Custo total das internações ativas: **R$ 48.800** (7 leitos)

---

**💸 Análise de custos por setor:**

| Setor | Pacientes | Custo Total | % do Total |
|-------|-----------|-------------|------------|
| UTI | 3 | R$ 27.700 | 56,7% |
| Enfermaria | 4 | R$ 21.100 | 43,3% |

---

**⚠️ Alertas financeiros:**

1. **Ocupação de leitos em 84%** → se ultrapassar 90%: custo extra estimado de **R$ 28.000/dia**
2. **Carlos Ramos (UTI-03, 4 dias)** → projeção: R$ 18.600 total na internação
3. **Exames urgentes pendentes** → cada hora de atraso aumenta risco de cirurgia emergencial (~R$ 12.000 a mais)
4. **Pessoal = 48% dos custos** → considerar realocar equipe antes de chamar plantonistas extras

---

**📈 Projeção mensal:**
- Tendência atual: **R$ 4,26M/mês** *(budget: R$ 4,35M)* ✅
- Margem disponível: R$ 90.000

**→ Encaminhado ao Agente Diretor:** Priorizar altas em ENF-07 e ENF-20 para liberar leitos e reduzir custo variável.
""",

    "atendimento": """
### ⏱️ Análise de Filas — Agente Atendimento

**📋 Status atual das filas (7 setores):**

| Setor | Aguardando | Tempo | Meta | Status |
|-------|-----------|-------|------|--------|
| Emergência | 22 | 18 min | 20 min | ✅ OK |
| **Clínica Geral** | **41** | **52 min** | 30 min | 🔴 **Crítico** |
| Laboratório | 18 | 35 min | 30 min | 🟡 Atenção |
| Radiologia | 9 | 22 min | 25 min | ✅ OK |
| **Cirurgia** | 5 | **120 min** | 90 min | 🟡 Atenção |
| Neurologia | 7 | 28 min | 30 min | ✅ OK |
| Cardiologia | 12 | 40 min | 35 min | 🟡 Atenção |

---

**🚨 Gargalo crítico — Clínica Geral:**
- 41 pacientes aguardando, **+22 min acima da meta**
- Causa: 2 médicos da Clínica Geral desviados para Emergência às 09:00h
- Estimativa de abandono: **8 pacientes/hora** se não corrigido

**🟡 Atenção — Cirurgia:**
- 120 min de espera (meta: 90 min) → falta de sala disponível
- Paulo Henrique aguarda colecistite eletiva → pode ser reagendado para amanhã

---

**🛠️ Ações recomendadas:**
1. ✅ Redirecionar 2 clínicos gerais para atendimento direto → redução de ~20 min em 40 min
2. ✅ Acionar residente para suporte ao Laboratório
3. ✅ Reagendar cirurgia eletiva de Paulo Henrique → libera sala para casos urgentes
4. ✅ Reforçar Cardiologia com 1 especialista (12 aguardando, Ana Souza é crítica)

**→ Encaminhado ao Agente Diretor:** Protocolo de reforço de equipe para Clínica Geral e Cardiologia.
""",

    "diretor": """
### 👑 RELATÓRIO EXECUTIVO CONSOLIDADO — Agente Diretor

*Baseado nas análises: Agente Médico + Agente Financeiro + Agente Atendimento*

---

## 🎯 DECISÕES PRIORITÁRIAS — Próximas 2 horas

### 🔴 URGÊNCIA MÁXIMA — Clínica
| # | Ação | Responsável | Prazo |
|---|------|------------|-------|
| 1 | Acionar cardiologista para Ana Souza (IAM + eco pendente) | Chefia Médica | **Imediato** |
| 2 | Liberar sala de ressonância para Fernanda Costa (trauma) | Radiologia | **15 min** |
| 3 | Monitorar Roberto Silva (arritmia, UTI-02) a cada 2h | UTI | **Imediato** |

### 🟡 OPERACIONAL — Filas e Leitos
| # | Ação | Responsável | Prazo |
|---|------|------------|-------|
| 4 | Realocar 2 clínicos gerais (fila: 52 min, meta: 30 min) | Coordenação | **30 min** |
| 5 | Reagendar cirurgia eletiva de Paulo Henrique | Cirurgia | **60 min** |
| 6 | Revisar alta de Maria Oliveira e Lucas Freitas (exames normais) | Clínica Geral | **2 horas** |

### 💰 FINANCEIRO — Controle de Custos
| # | Ação | Responsável | Prazo |
|---|------|------------|-------|
| 7 | Avaliar alta de ENF-07 (Pedro, 6 dias, estável) | Pneumologia | **2 horas** |
| 8 | Congelar internações eletivas até ocupação < 80% | Diretoria | **Imediato** |

---

## 📊 ÍNDICES DO TURNO

| Indicador | Valor | Meta | Status |
|-----------|-------|------|--------|
| Ocupação de leitos | 84% | < 80% | 🔴 |
| Custo diário | R$ 142k | R$ 145k | 🟢 |
| Pacientes críticos | 18 | < 15 | 🔴 |
| Filas fora da meta | 3/7 setores | 0 | 🟡 |
| Exames urgentes pendentes | 2 | 0 | 🔴 |

---

## ⚠️ STATUS GERAL DO HOSPITAL: ATENÇÃO

> Intervenção necessária nas próximas **2 horas** para evitar escalada de risco clínico e extrapolação orçamentária.

*Relatório gerado automaticamente pelo Sistema Multiagente — {hora}*
""".format(hora=datetime.now().strftime("%d/%m/%Y %H:%M")),
}


# ──────────────────────────────────────────────────────────────
#  API CLAUDE
# ──────────────────────────────────────────────────────────────
def obter_api_key() -> str:
    """Busca API Key: primeiro nos secrets do Streamlit Cloud, depois na sessão."""
    try:
        return st.secrets["ANTHROPIC_API_KEY"]
    except Exception:
        return st.session_state.get("api_key", "")


def chamar_claude(prompt: str, contexto: str) -> Optional[str]:
    api_key = obter_api_key()
    if not api_key:
        return None

    headers = {
        "Content-Type": "application/json",
        "x-api-key": api_key,
        "anthropic-version": "2023-06-01",
    }
    payload = {
        "model": "claude-sonnet-4-20250514",
        "max_tokens": 1024,
        "system": (
            "Você é um agente especialista num sistema hospitalar inteligente de BI. "
            "Analise os dados fornecidos e responda de forma executiva e objetiva em português. "
            "Use markdown: tabelas, negrito, listas. Seja direto e foque em ações práticas."
        ),
        "messages": [{"role": "user", "content": f"{prompt}\n\n---\nDados do sistema:\n{contexto}"}],
    }
    try:
        r = requests.post(
            "https://api.anthropic.com/v1/messages",
            json=payload, headers=headers, timeout=30
        )
        if r.status_code == 200:
            return r.json()["content"][0]["text"]
        st.error(f"Erro na API ({r.status_code}): {r.text[:300]}")
        return None
    except requests.exceptions.Timeout:
        st.error("Tempo de resposta esgotado. Usando análise pré-definida.")
        return None
    except Exception as e:
        st.error(f"Erro de conexão: {e}")
        return None


def montar_contexto(df_p, df_e, df_f, df_i) -> str:
    return f"""
PACIENTES ({len(df_p)} registros):
{df_p.to_string(index=False)}

EXAMES ({len(df_e)} registros):
{df_e.to_string(index=False)}

FILAS ({len(df_f)} setores):
{df_f.to_string(index=False)}

INTERNAÇÕES ({len(df_i)} leitos):
{df_i.to_string(index=False)}

KPIs ATUAIS:
- Pacientes hoje: 247 | Críticos: 18 (+4 nas últimas 6h)
- Ocupação leitos: 84% (meta < 80%) | UTI: 100%
- Custo diário: R$ 142.000 (meta R$ 145.000)
- Tempo médio de espera: 38 min (meta 30 min)
- Exames pendentes urgentes: 2 (E-0201, E-0206)
"""


PROMPTS_AGENTES = {
    "medico": (
        "Você é o AGENTE MÉDICO. Analise os dados clínicos dos pacientes e exames. "
        "Identifique pacientes críticos, exames urgentes pendentes e emita recomendações clínicas prioritárias."
    ),
    "financeiro": (
        "Você é o AGENTE FINANCEIRO. Analise os custos hospitalares, internações por setor (UTI vs Enfermaria) "
        "e o orçamento diário. Identifique riscos financeiros e oportunidades de otimização de custo."
    ),
    "atendimento": (
        "Você é o AGENTE DE ATENDIMENTO. Analise as filas por setor, compare tempo de espera com a meta "
        "e identifique gargalos operacionais. Proponha ações concretas para reduzir o tempo de espera."
    ),
    "diretor": (
        "Você é o AGENTE DIRETOR. Consolide as análises médica, financeira e operacional. "
        "Emita um relatório executivo com tabela de decisões prioritárias, indicadores do turno e status geral do hospital."
    ),
}


# ──────────────────────────────────────────────────────────────
#  SIDEBAR
# ──────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🏥 Hospital Inteligente")
    st.markdown("**Sistema BI Multiagente**")
    st.divider()

    st.markdown("### 🔑 API Key")
    api_input = st.text_input(
        "Anthropic API Key (opcional)",
        type="password",
        placeholder="sk-ant-...",
        help="Cole sua chave para ativar IA real (Claude). Sem ela, os agentes usam análises pré-definidas.",
    )
    if api_input:
        st.session_state["api_key"] = api_input
        st.success("✅ API Key configurada!")
    elif obter_api_key():
        st.success("✅ API Key carregada via Secrets")
    else:
        st.info("💡 Sem API Key: agentes simulados")

    st.divider()

    st.markdown("### 📁 Base de Dados")
    tab_sel = st.radio(
        "Ver tabela:",
        ["Pacientes", "Exames", "Filas", "Internações"],
        label_visibility="collapsed",
    )

    st.divider()

    st.markdown("### 🤖 Agentes")
    st.markdown("🩺 **Médico** — Clínica e exames")
    st.markdown("💰 **Financeiro** — Custos e orçamento")
    st.markdown("⏱️ **Atendimento** — Filas e espera")
    st.markdown("👑 **Diretor** — Decisão consolidada")

    st.divider()
    st.caption(f"🕐 {datetime.now().strftime('%d/%m/%Y %H:%M')}")
    st.caption("Projeto Final · Disciplina de BI")


# ──────────────────────────────────────────────────────────────
#  CARREGA DADOS
# ──────────────────────────────────────────────────────────────
df_pac = get_pacientes()
df_exa = get_exames()
df_fil = get_filas()
df_int = get_internacoes()
df_sem = get_atendimentos_semana()
df_cus = get_custos_mensais()


# ──────────────────────────────────────────────────────────────
#  HEADER
# ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="hosp-header">
  <div>
    <h1>🏥 Hospital Inteligente — Sistema BI Multiagente</h1>
    <p>Arquitetura com 4 Agentes de IA &nbsp;·&nbsp; Base: Pacientes · Exames · Filas · Internações &nbsp;·&nbsp; Projeto Final BI</p>
  </div>
  <div class="live-pill">🟢 &nbsp;Sistema ativo</div>
</div>
""", unsafe_allow_html=True)


# ──────────────────────────────────────────────────────────────
#  KPIs
# ──────────────────────────────────────────────────────────────
st.markdown('<div class="sec-title">📊 KPIs — Indicadores em Tempo Real</div>', unsafe_allow_html=True)

c1,c2,c3,c4,c5,c6 = st.columns(6)
c1.metric("👥 Pacientes hoje",   "247",     "+12% vs ontem")
c2.metric("⏱️ Espera média",     "38 min",  "+8 min na meta",  delta_color="inverse")
c3.metric("🛏️ Leitos ocupados",  "84%",     "Alerta > 80%",    delta_color="inverse")
c4.metric("🔬 Exames pendentes", "53",      "→ Estável",        delta_color="off")
c5.metric("💰 Custo diário",     "R$142k",  "-3% vs meta")
c6.metric("🚨 Críticos",         "18",      "+4 nas 6h",        delta_color="inverse")


# ──────────────────────────────────────────────────────────────
#  GRÁFICOS
# ──────────────────────────────────────────────────────────────
st.markdown('<div class="sec-title">📈 Dashboards Analíticos</div>', unsafe_allow_html=True)

g1, g2 = st.columns(2)

# Gráfico 1 — Atendimentos por especialidade
with g1:
    df_melt = df_sem.melt(id_vars="Dia", var_name="Especialidade", value_name="Atendimentos")
    fig1 = px.bar(
        df_melt, x="Dia", y="Atendimentos", color="Especialidade",
        title="Atendimentos por Especialidade — Semana",
        color_discrete_sequence=["#3b82f6","#22c55e","#f59e0b","#ef4444","#7c3aed"],
        barmode="group", height=300,
    )
    fig1.update_layout(
        plot_bgcolor="white", paper_bgcolor="white",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, font_size=11),
        margin=dict(t=50, b=20, l=20, r=20),
        font=dict(family="Plus Jakarta Sans"),
        title_font_size=13,
    )
    fig1.update_xaxes(showgrid=False)
    fig1.update_yaxes(gridcolor="#f1f5f9")
    st.plotly_chart(fig1, use_container_width=True)

# Gráfico 2 — Custos por categoria (pizza)
with g2:
    fig2 = px.pie(
        values=[48, 22, 18, 12],
        names=["Pessoal (48%)", "Medicamentos (22%)", "Equipamentos (18%)", "Outros (12%)"],
        title="Distribuição de Custos Hospitalares",
        color_discrete_sequence=["#3b82f6","#22c55e","#f59e0b","#7c3aed"],
        hole=0.48, height=300,
    )
    fig2.update_traces(textfont_size=12, pull=[0.03,0,0,0])
    fig2.update_layout(
        plot_bgcolor="white", paper_bgcolor="white",
        legend=dict(orientation="h", yanchor="bottom", y=-0.15, font_size=11),
        margin=dict(t=50, b=30, l=20, r=20),
        font=dict(family="Plus Jakarta Sans"),
        title_font_size=13,
    )
    st.plotly_chart(fig2, use_container_width=True)

g3, g4 = st.columns(2)

# Gráfico 3 — Custos mensais vs meta
with g3:
    fig3 = go.Figure()
    fig3.add_trace(go.Scatter(
        x=df_cus["Mês"], y=df_cus["Custo"],
        mode="lines+markers", name="Custo Real",
        line=dict(color="#3b82f6", width=2.5),
        marker=dict(size=6, color="#3b82f6"),
    ))
    fig3.add_trace(go.Scatter(
        x=df_cus["Mês"], y=df_cus["Meta"],
        mode="lines", name="Meta",
        line=dict(color="#ef4444", width=1.8, dash="dash"),
    ))
    fig3.update_layout(
        title="Custos Mensais vs Meta (R$)",
        plot_bgcolor="white", paper_bgcolor="white",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, font_size=11),
        margin=dict(t=50, b=20, l=20, r=20),
        height=290,
        font=dict(family="Plus Jakarta Sans"),
        title_font_size=13,
        yaxis=dict(tickformat=",.0f", gridcolor="#f1f5f9"),
        xaxis=dict(showgrid=False),
    )
    st.plotly_chart(fig3, use_container_width=True)

# Gráfico 4 — Filas vs meta
with g4:
    fig4 = go.Figure()
    fig4.add_trace(go.Bar(
        x=df_fil["Setor"], y=df_fil["Tempo_Medio"],
        name="Tempo Atual", marker_color="#3b82f6",
    ))
    fig4.add_trace(go.Bar(
        x=df_fil["Setor"], y=df_fil["Meta"],
        name="Meta", marker_color="#f59e0b", opacity=0.7,
    ))
    fig4.update_layout(
        title="Tempo de Espera vs Meta por Setor (min)",
        plot_bgcolor="white", paper_bgcolor="white",
        barmode="group",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, font_size=11),
        margin=dict(t=50, b=20, l=20, r=20),
        height=290,
        font=dict(family="Plus Jakarta Sans"),
        title_font_size=13,
        yaxis=dict(gridcolor="#f1f5f9"),
        xaxis=dict(showgrid=False),
    )
    st.plotly_chart(fig4, use_container_width=True)


# ──────────────────────────────────────────────────────────────
#  GRÁFICO — Risco dos Pacientes
# ──────────────────────────────────────────────────────────────
st.markdown('<div class="sec-title">🔬 Análise de Risco dos Pacientes</div>', unsafe_allow_html=True)

fig5 = px.scatter(
    df_pac, x="Idade", y="Risco",
    color="Status", size="Risco",
    hover_data=["Paciente","Especialidade"],
    title="Risco Clínico por Idade e Especialidade",
    color_discrete_map={
        "Crítico":"#ef4444","Estável":"#22c55e",
        "Obs.":"#f59e0b","Internado":"#3b82f6","Alta":"#94a3b8",
    },
    height=280,
    labels={"Risco":"Nível de Risco (0-10)","Idade":"Idade (anos)"},
)
fig5.update_layout(
    plot_bgcolor="white", paper_bgcolor="white",
    margin=dict(t=40, b=20, l=20, r=20),
    font=dict(family="Plus Jakarta Sans"),
    xaxis=dict(showgrid=False),
    yaxis=dict(gridcolor="#f1f5f9"),
)
st.plotly_chart(fig5, use_container_width=True)


# ──────────────────────────────────────────────────────────────
#  BASE DE DADOS
# ──────────────────────────────────────────────────────────────
st.markdown('<div class="sec-title">🗄️ Base de Dados</div>', unsafe_allow_html=True)

STATUS_EMOJI = {
    "Crítico":"🔴","Estável":"🟢","Obs.":"🟡","Internado":"🔵",
    "Alta":"⚪","OK":"🟢","Atenção":"🟡","Urgente":"🔴",
    "Em andamento":"🟡","Concluído":"🟢",
}

if tab_sel == "Pacientes":
    df_show = df_pac.copy()
    df_show["Status"] = df_show["Status"].map(lambda x: f"{STATUS_EMOJI.get(x,'')} {x}")
    df_show["Risco"]  = df_show["Risco"].map(lambda x: "🔥"*(x//3+1) if x >= 3 else "⚪ Baixo")
    st.dataframe(df_show, use_container_width=True, hide_index=True)

elif tab_sel == "Exames":
    df_show = df_exa.copy()
    df_show["Status"] = df_show["Status"].map(lambda x: f"{STATUS_EMOJI.get(x,'')} {x}")
    df_show["Tempo_espera_h"] = df_show["Tempo_espera_h"].map(lambda x: f"{x:.1f}h")
    st.dataframe(df_show, use_container_width=True, hide_index=True)

elif tab_sel == "Filas":
    df_show = df_fil.copy()
    df_show["Variação"] = df_show.apply(
        lambda r: f"🔺 +{r['Tempo_Medio']-r['Meta']} min" if r["Tempo_Medio"] > r["Meta"]
                  else f"🔻 -{r['Meta']-r['Tempo_Medio']} min", axis=1
    )
    df_show["Status"] = df_show["Status"].map(lambda x: f"{STATUS_EMOJI.get(x,'')} {x}")
    st.dataframe(df_show, use_container_width=True, hide_index=True)

else:
    df_show = df_int.copy()
    df_show["Status"]   = df_show["Status"].map(lambda x: f"{STATUS_EMOJI.get(x,'')} {x}")
    df_show["Custo_R$"] = df_show["Custo_R$"].map(lambda x: f"R$ {x:,.0f}")
    st.dataframe(df_show, use_container_width=True, hide_index=True)


# ──────────────────────────────────────────────────────────────
#  AGENTES DE IA
# ──────────────────────────────────────────────────────────────
st.markdown('<div class="sec-title">🤖 Organização de IA — Agentes Multiagente</div>', unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

agente_acionado = None

with col1:
    with st.container(border=True):
        st.markdown("🩺")
        st.markdown("**Agente Médico**")
        st.caption("Analisa sintomas, exames e prioridades clínicas")
        if st.button("Consultar", key="btn_med", use_container_width=True):
            agente_acionado = "medico"

with col2:
    with st.container(border=True):
        st.markdown("💰")
        st.markdown("**Agente Financeiro**")
        st.caption("Monitora custos hospitalares e orçamento")
        if st.button("Consultar", key="btn_fin", use_container_width=True):
            agente_acionado = "financeiro"

with col3:
    with st.container(border=True):
        st.markdown("⏱️")
        st.markdown("**Agente Atendimento**")
        st.caption("Analisa filas, espera e gargalos operacionais")
        if st.button("Consultar", key="btn_atd", use_container_width=True):
            agente_acionado = "atendimento"

with col4:
    with st.container(border=True):
        st.markdown("👑")
        st.markdown("**Agente Diretor**")
        st.caption("Consolida todos os agentes e decide")
        if st.button("Relatório Completo", key="btn_dir", use_container_width=True, type="primary"):
            agente_acionado = "diretor"

if agente_acionado:
    st.session_state["agente_ativo"] = agente_acionado

agente_ativo = st.session_state.get("agente_ativo")

# ── Output ──
if agente_ativo:
    st.markdown("---")
    st.markdown('<div class="sec-title">💬 Análise dos Agentes de IA</div>', unsafe_allow_html=True)

    agentes_rodar = (
        ["medico","financeiro","atendimento","diretor"]
        if agente_ativo == "diretor" else [agente_ativo]
    )

    contexto = montar_contexto(df_pac, df_exa, df_fil, df_int)
    tem_api  = bool(obter_api_key())

    for ag in agentes_rodar:
        with st.expander(
            {"medico":"🩺 Agente Médico","financeiro":"💰 Agente Financeiro",
             "atendimento":"⏱️ Agente Atendimento","diretor":"👑 Agente Diretor"}[ag],
            expanded=True
        ):
            if tem_api:
                with st.spinner("Analisando com IA real (Claude)..."):
                    resposta = chamar_claude(PROMPTS_AGENTES[ag], contexto)
                st.markdown(resposta if resposta else RESPOSTAS[ag])
            else:
                st.markdown(RESPOSTAS[ag])

else:
    st.info("👆 Clique em um dos agentes acima para ativar a análise de IA.")


# ──────────────────────────────────────────────────────────────
#  FOOTER
# ──────────────────────────────────────────────────────────────
st.divider()
st.markdown(f"""
<div class="footer-bar">
  <span>🏥 Hospital Inteligente — Sistema BI Multiagente</span>
  <span>📚 Projeto Final · Disciplina de Business Intelligence</span>
  <span>🕐 {datetime.now().strftime('%d/%m/%Y %H:%M')}</span>
</div>
""", unsafe_allow_html=True)
