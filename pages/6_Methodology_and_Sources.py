import streamlit as st
import pandas as pd
from ui_helpers import load_css, soft_card, hero_box, style_plotly_chart

st.set_page_config(page_title="Methodology & Sources", layout="wide")
load_css()


# Header
st.title("Methodology & Sources")
st.caption(
    "How the dashboard separates real data, reported values, targets, and interpretation."
)

hero_box(
    "This project is not only a chart dashboard.",
    "It combines public datasets, reported figures, and structured reasoning to evaluate whether the 2030 World Cup could create long-term benefit for Morocco.",
)

st.subheader("Methodology principle")

hero_box(
    "Separate facts, targets, and interpretation.",
    "The dashboard is designed to avoid pretending that all numbers have the same certainty. Historical data, reported values, future targets, and author assessment are treated differently.",
)

st.divider()


# Data types
st.subheader("Data types used in this project")

col1, col2, col3 = st.columns(3)

with col1:
    soft_card(
        "Historical data",
        "Values from public datasets, mainly World Bank World Development Indicators. Used for long-term trends, pre-COVID comparisons, and baseline analysis.",
    )

with col2:
    soft_card(
        "Reported data",
        "Recent values from official reporting or reliable news sources. Used when public downloadable datasets do not yet include the newest figures.",
    )

with col3:
    soft_card(
        "Targets and scenarios",
        "Future values are not treated as facts. They are used for comparison, scenario analysis, and discussion of what would need to happen.",
    )

col4, col5, col6 = st.columns(3)

with col4:
    soft_card(
        "Author assessment",
        "Scores such as risk, legacy, and social impact are interpretive. They are used to make assumptions visible, not to claim official measurement.",
    )

with col5:
    soft_card(
        "Reasoning model",
        "The final verdict combines weighted positive and negative factors. The model is transparent so readers can challenge or adjust assumptions.",
    )

with col6:
    soft_card(
        "Limitations",
        "The dashboard supports discussion. It does not prove causality or predict the future with certainty.",
    )

st.divider()


# Evidence strength
st.subheader("Evidence strength")

evidence_data = pd.DataFrame(
    {
        "Evidence type": [
            "Strong",
            "Medium",
            "Interpretive",
        ],
        "Used for": [
            "World Bank historical indicators such as tourist arrivals, GDP growth, unemployment, investment growth, and inflation.",
            "Recent reported tourism records, infrastructure budgets, and World Cup preparation figures from official or reliable reporting.",
            "Legacy scores, risk scores, social impact scores, scenarios, and the long-term verdict model.",
        ],
        "How to read it": [
            "Good for showing historical trends and baseline conditions.",
            "Useful for current context, but should be updated if better official datasets become available.",
            "Not official data. It is structured reasoning based on the evidence collected in the dashboard.",
        ],
    }
)

st.dataframe(evidence_data, use_container_width=True, hide_index=True)

st.divider()


# Analytical frameworks
st.subheader("Analytical frameworks used")

col_a, col_b = st.columns(2)

with col_a:
    soft_card(
        "Tourism quality framework",
        "The tourism page does not treat more visitors as automatically good. It asks whether growth creates repeat tourism, regional tourism, year-round demand, and local business income.",
    )

    soft_card(
        "Infrastructure legacy framework",
        "The infrastructure page separates long-term public value from event-only spending. A project is stronger if residents can keep using it after 2030.",
    )

with col_b:
    soft_card(
        "Household-pressure framework",
        "The economic page looks beyond GDP by including inflation, jobs, groceries, fuel, rent, transport, and whether households feel improvement.",
    )

    soft_card(
        "Who-benefits framework",
        "The social page asks who captures the gains and who carries the risks: host cities, investors, small businesses, renters, workers, and non-host regions.",
    )

st.divider()


# Sources table
st.subheader("Sources table")

try:
    sources = pd.read_csv("data/sources.csv")
    st.dataframe(sources, use_container_width=True, hide_index=True)
except FileNotFoundError:
    st.warning("sources.csv was not found. Please create it inside the data folder.")

st.divider()


# What the project can and cannot answer
st.subheader("What this project can and cannot answer")

can_col, cannot_col = st.columns(2)

with can_col:
    soft_card(
        "What it can do",
        "Show historical trends, organize public evidence, compare opportunities and risks, make assumptions visible, and support a more serious discussion about long-term impact.",
    )

    soft_card(
        "What it can help ask",
        "Will benefits last? Who benefits? Who may be left out? What conditions make the World Cup more likely to become development instead of spectacle?",
    )

with cannot_col:
    soft_card(
        "What it cannot prove",
        "It cannot prove that the World Cup directly causes future economic growth, tourism growth, job creation, or social improvement.",
    )

    soft_card(
        "What remains uncertain",
        "Final impact depends on future policy choices, project execution, global tourism conditions, prices, maintenance, regional planning, and post-2030 use.",
    )

st.divider()


# Core assumptions
st.subheader("Core assumptions")

assumptions = pd.DataFrame(
    {
        "Assumption": [
            "Infrastructure is more valuable when it solves existing public needs.",
            "Tourism growth is stronger when it creates repeat visits and local spending.",
            "Economic success should be judged by household experience, not only GDP.",
            "Social benefit depends on distribution, not only national totals.",
            "The World Cup is a development opportunity only if benefits remain after 2030.",
        ],
        "Why it matters": [
            "This separates resident-useful projects from image-focused projects.",
            "This avoids treating one-time visitor spikes as long-term success.",
            "This connects the analysis to groceries, rent, fuel, jobs, and transport.",
            "This asks whether ordinary people, small businesses, and regions share the benefits.",
            "This keeps the project focused on legacy rather than spectacle.",
        ],
    }
)

st.dataframe(assumptions, use_container_width=True, hide_index=True)

st.divider()


# Limitations
st.subheader("Limitations")

soft_card(
    "Recent data availability",
    "Some recent values may come from reporting instead of downloadable datasets because official datasets can lag behind current events.",
)

soft_card(
    "No causal proof",
    "The dashboard does not prove that the World Cup alone causes changes in tourism, GDP, jobs, or inflation. It provides context and structured reasoning.",
)

soft_card(
    "Subjective scoring",
    "Legacy, risk, and social scores are author assessments. They are useful because they make the reasoning visible, but they should be debated rather than treated as objective truth.",
)

soft_card(
    "Future uncertainty",
    "The final impact depends on project execution, governance, global tourism trends, public spending choices, regional policy, and how infrastructure is used after 2030.",
)

st.divider()


# Final note
st.subheader("Final methodology note")

hero_box(
    "The project’s value is in the questions as much as the charts.",
    "A simple dashboard might only show that tourism or investment increased. This dashboard asks whether the increase becomes lasting, inclusive, useful, and connected to daily life.",
)
