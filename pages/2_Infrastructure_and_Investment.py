import streamlit as st
import pandas as pd
import plotly.express as px
from ui_helpers import load_css, soft_card, hero_box, style_plotly_chart

st.set_page_config(page_title="Infrastructure & Investment", layout="wide")
load_css()


# Load data
df = pd.read_csv("data/infrastructure_projects.csv")


# Calculations
total_mad = df[df["investment_unit"] == "billion MAD"]["investment_value"].sum()
total_projects = len(df)
avg_legacy = df["legacy_score"].mean()
avg_risk = df["risk_score"].mean()
mad_df = df[df["investment_unit"] == "billion MAD"]


# Classify infrastructure projects
def classify_project(row):
    if row["legacy_score"] >= 8 and row["risk_score"] <= 5:
        return "Strong legacy"
    if row["legacy_score"] >= 7 and row["risk_score"] > 5:
        return "High potential, needs management"
    if row["legacy_score"] < 6 and row["risk_score"] >= 6:
        return "Event-only risk"
    return "Mixed outcome"


df["legacy_type"] = df.apply(classify_project, axis=1)

strong_legacy_count = len(df[df["legacy_type"] == "Strong legacy"])
event_risk_count = len(df[df["legacy_type"] == "Event-only risk"])


# Header
st.title("Infrastructure & Investment")
st.caption(
    "Will World Cup infrastructure become long-term national value or short-term event spending?"
)

hero_box(
    "The infrastructure question is not just “how much is being built?”",
    "The better question is whether these projects solve long-term needs after 2030. Airports and rail can become national assets. Stadiums and image-focused upgrades are riskier if they do not serve everyday life after the tournament.",
)

st.subheader("Main infrastructure question")

hero_box(
    "Is this legacy infrastructure or event-only spending?",
    "Infrastructure becomes a legacy when it remains useful for residents, workers, students, tourists and businesses after the World Cup. It becomes event-only spending when it mainly exists to impress visitors during the tournament.",
)

st.divider()


# Metrics
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Tracked Projects", total_projects)

with col2:
    st.metric("Tracked MAD Investment", f"{total_mad:.1f}B MAD")

with col3:
    st.metric("Strong Legacy Projects", strong_legacy_count)

with col4:
    st.metric("Event-Only Risk", event_risk_count)

st.divider()


# Framework
st.subheader("Legacy vs event-only framework")

col_a, col_b = st.columns(2)

with col_a:
    soft_card(
        "Legacy infrastructure",
        "Useful after 2030, solves an existing problem, improves mobility or access, supports tourism and business, and benefits residents as well as visitors.",
    )

    soft_card(
        "Examples in this project",
        "Airport capacity, rail expansion, road upgrades, and transport projects are stronger legacy candidates because they can be used every day after the tournament.",
    )

with col_b:
    soft_card(
        "Event-only infrastructure",
        "Useful mainly during the tournament, expensive to maintain, concentrated around image or spectacle, and weakly connected to everyday public needs.",
    )

    soft_card(
        "Examples in this project",
        "Stadium spending is more uncertain because its long-term value depends on regular use, maintenance costs, and whether it serves communities after 2030.",
    )

st.divider()


# Investment by category
st.subheader("Investment by category")

fig = px.bar(
    mad_df,
    x="category",
    y="investment_value",
    color="category",
    title="Tracked Infrastructure Investment by Category",
    labels={
        "category": "Category",
        "investment_value": "Investment value (billion MAD)",
    },
)

fig.update_layout(showlegend=False)
fig = style_plotly_chart(fig, height=480)

st.plotly_chart(fig, use_container_width=True)

soft_card(
    "Answer from the investment data",
    "The largest tracked spending is tied to transport infrastructure, especially rail and airports. This is important because transport projects have a clearer path to long-term usefulness than event-specific facilities.",
)

soft_card(
    "Reading note",
    "This chart only compares projects listed in billion MAD. The stadium investment is reported in USD, so it is tracked separately instead of being mixed into this chart.",
)

st.divider()


# Legacy classification
st.subheader("Project classification")

legacy_counts = df["legacy_type"].value_counts().reset_index()
legacy_counts.columns = ["legacy_type", "count"]

fig_class = px.bar(
    legacy_counts,
    x="legacy_type",
    y="count",
    title="Infrastructure Projects by Legacy Category",
    labels={
        "legacy_type": "Legacy category",
        "count": "Number of projects",
    },
)

fig_class = style_plotly_chart(fig_class, height=430)

st.plotly_chart(fig_class, use_container_width=True)

soft_card(
    "Why this classification matters",
    "A World Cup can speed up useful national projects, but it can also justify rushed spending. Classifying projects by legacy value makes the tradeoff visible instead of assuming all infrastructure is automatically good.",
)

st.divider()


# Legacy vs risk chart
st.subheader("Legacy value vs risk")

fig_scatter = px.scatter(
    df,
    x="risk_score",
    y="legacy_score",
    size="investment_value",
    color="legacy_type",
    hover_name="project",
    hover_data=["category", "description"],
    title="Infrastructure Legacy Score vs Risk Score",
    labels={
        "risk_score": "Risk score /10",
        "legacy_score": "Legacy score /10",
        "investment_value": "Investment value",
        "legacy_type": "Legacy type",
    },
)

fig_scatter.update_xaxes(range=[0, 10])
fig_scatter.update_yaxes(range=[0, 10])
fig_scatter = style_plotly_chart(fig_scatter, height=540)

st.plotly_chart(fig_scatter, use_container_width=True)

col_c, col_d = st.columns(2)

with col_c:
    soft_card(
        "Best-case zone",
        "High legacy and lower risk projects are the strongest candidates for long-term national benefit. These are projects people can keep using after 2030.",
    )

with col_d:
    soft_card(
        "Warning zone",
        "High-risk and lower-legacy projects are more likely to become expensive symbols. They may look impressive during the tournament but provide weaker everyday value later.",
    )

st.divider()


# Who benefits
st.subheader("Who benefits from infrastructure investment?")

benefit_col, left_out_col = st.columns(2)

with benefit_col:
    soft_card(
        "Likely winners",
        "Host cities, travelers, tourism operators, construction firms, logistics, airlines, rail users, and businesses connected to major transport routes.",
    )

with left_out_col:
    soft_card(
        "Risk of being left out",
        "Non-host regions, lower-income neighborhoods, people far from new transport links, and communities affected by construction without receiving long-term access.",
    )

soft_card(
    "Inclusive infrastructure answer",
    "Infrastructure becomes more inclusive when it improves daily mobility, connects regions, reduces travel friction, and supports public use after the World Cup rather than only serving tournament routes.",
)

st.divider()


# Project tracker
st.subheader("Project tracker")

st.dataframe(
    df[
        [
            "project",
            "category",
            "investment_value",
            "investment_unit",
            "legacy_score",
            "risk_score",
            "legacy_type",
            "status",
            "description",
        ]
    ],
    use_container_width=True,
    hide_index=True,
)

st.divider()


# Conditions for success
st.subheader("Conditions for long-term infrastructure success")

condition_col_1, condition_col_2 = st.columns(2)

with condition_col_1:
    soft_card(
        "Condition 1: Everyday usefulness",
        "Projects should solve real transport, tourism, business, or mobility problems after 2030.",
    )

    soft_card(
        "Condition 2: Regional connection",
        "Infrastructure should not only beautify host cities. It should improve connections between regions and expand access.",
    )

with condition_col_2:
    soft_card(
        "Condition 3: Post-event maintenance",
        "Large projects need realistic maintenance plans. A facility is not a legacy if it becomes too expensive to operate.",
    )

    soft_card(
        "Condition 4: Resident-first planning",
        "The strongest legacy happens when projects make life better for residents, not only visitors, sponsors, and broadcasters.",
    )

st.divider()


# Infrastructure verdict
st.subheader("Infrastructure verdict")

hero_box(
    "Infrastructure is the strongest long-term argument for hosting — if it is resident-useful.",
    "Airports and rail look like the strongest legacy candidates because they can support tourism, mobility, and economic activity after 2030. Stadiums and image-focused upgrades are more fragile: they need clear post-event use or they risk becoming expensive symbols.",
)

st.caption(
    "Sources include Reuters reporting on airport expansion, rail expansion, stadium investment, and highway infrastructure reporting. Legacy and risk scores are author assessments based on long-term usefulness and potential financial/social risk."
)
