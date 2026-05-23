# Dashboard-Adaptable

# Higienizador Universal de Dados & Dashboard (GenAI)

Uma plataforma autônoma de **Data Cleansing (Higienização de Dados)** e Business Intelligence projetada para converter, padronizar e analisar qualquer planilha ou arquivo CSV corrompido, bagunçado ou mal formatado do mundo real.

O diferencial do sistema é o uso do modelo **Gemini 2.5 Flash**, atuando de forma totalmente agnóstica. Em vez de scripts engessados para colunas específicas, o pipeline consome o arquivo como um bloco de texto bruto e aplica inteligência contextual para caçar anomalias, estruturando a saída em um CSV limpo e pronto para consumo analítico.

---

## Recursos e Funcionalidades

*   **Ingestão Agnóstica Universal:** O motor processa dados de qualquer domínio (Vendas, Logs de Infraestrutura, Resultados de Testes de QA) sem necessidade de mapear previamente os nomes das colunas no código.
*   **Higienização Cognitiva via LLM:**
    *   Remoção de duplicatas conceituais ou reais causadas por falhas de digitação ou lag de sistemas.
    *   Padronização de caixas de texto (ajuste automático para *Title Case*).
    *   Normalização matemática de unidades misturadas (ex: convertendo strings como `450 ms`, `0.45s`, `R$ 59.90` ou valores nulos textuais como `N/A` em dados numéricos puros).
    *   Tratamento preditivo de dados vazios ou ausentes (preenchendo com `'Não Informado'` ou `0`).
*   **Leitura Textual Pura à Prova de Falhas:** O arquivo é ingerido inicialmente como string pura, impedindo que o interpretador nativo do C do Pandas quebre a aplicação ao encontrar linhas com vírgulas extras orfãs no texto livre.
*   **Saídas Estruturadas Seguras (Structured Outputs):** Utilização de `response_schema` rígido na chamada da API para forçar o Gemini a responder estritamente dentro de uma estrutura JSON que encapsula um CSV válido.
*   **Dashboard Auto-Adaptável:** Interface em Streamlit que separa colunas numéricas e textuais em tempo real, plotando gráficos analíticos automáticos baseados nas características dos dados limpos.

---

## Arquitetura do Pipeline

```text
Planilha "Suja" (Qualquer Contexto)
       │
       ▼
[ Interface Web - Streamlit ] ──► Ingestão Textual Pura (Evita ParserError)
       │
       ▼
[ Pipeline Engine - Python ]  ──► Prompt Engineering + Schema Estático CSV
       │
       ▼
[ API do Gemini (2.5-Flash) ] ──► Processamento e Higienização Cognitiva
       │
       ▼
Planilha Higienizada (CSV)     ──► Armazenada fisicamente em /dados_limpos
       │
       ▼
[ Dashboard Dinâmico ]        ──► Renderização de Gráficos Automatizados
