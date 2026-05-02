import streamlit as st
import pandas as pd
import plotly.express as px
from ui_helpers import load_css, soft_card, hero_box, style_plotly_chart

st.set_page_config(page_title="Long-Term Verdict", layout="wide")
load_css()


# Load data
df = pd.read_csv("data/long_term_scores.csv")


# Build scoring model
df["signed_score"] = df.apply(
    lambda row: (
        row["score"] if row["impact_direction"] == "Positive" else -row["score"]
    ),
    axis=1,
)

df["weighted_score"] = df["signed_score"] * df["weight"]

positive_df = df[df["impact_direction"] == "Positive"]
negative_df = df[df["impact_direction"] == "Negative"]

positive_total = positive_df["weighted_score"].sum()
negative_total = negative_df["weighted_score"].sum()
net_score = df["weighted_score"].sum()

max_possible = (df["weight"] * 10).sum()
benefit_index = ((net_score + max_possible) / (2 * max_possible)) * 100


# Verdict label
if benefit_index >= 70:
    verdict = "Likely beneficial long-term"
    verdict_type = "success"
elif benefit_index >= 55:
    verdict = "Potentially beneficial, but conditional"
    verdict_type = "warning"
else:
    verdict = "High risk of weak long-term benefit"
    verdict_type = "error"


# Scenario scores
best_case_score = min(100, benefit_index + 18)
middle_case_score = benefit_index
weak_case_score = max(0, benefit_index - 22)

scenario_df = pd.DataFrame(
    {
        "scenario": ["Best case", "Middle case", "Weak case"],
        "score": [best_case_score, middle_case_score, weak_case_score],
        "meaning": [
            "Infrastructure becomes useful, tourism keeps growing, benefits spread.",
            "Tourism and image improve, but benefits are uneven.",
            "Spending feels image-focused, jobs are temporary, daily pressure remains.",
        ],
    }
)


# Morocco Test data
morocco_test = pd.DataFrame(
    {
        "Test question": [
            "Will the infrastructure still be useful in 2040?",
            "Will small businesses benefit, or mostly large investors?",
            "Will tourism spread beyond the main cities?",
            "Will jobs last after the tournament?",
            "Will ordinary households feel improvement in daily life?",
        ],
        "Why it matters": [
            "Long-term value depends on everyday use after the event.",
            "The event is more inclusive if local businesses capture some value.",
            "A national event should not only strengthen already-developed areas.",
            "Temporary jobs create activity, but lasting jobs create development.",
            "Public support depends on groceries, transport, rent, and visible daily benefits.",
        ],
        "Current answer": [
            "Partly yes, especially for rail and airports; less certain for stadiums.",
            "Possible, but it requires intentional inclusion of local operators.",
            "Uncertain; this depends on tourism strategy and regional promotion.",
            "Uncertain; construction and event jobs may be temporary.",
            "Not guaranteed; this is the biggest social and political test.",
        ],
    }
)


# Header
st.title("Long-Term Verdict")
st.caption("Will the 2030 World Cup actually benefit Morocco long-term?")

hero_box(
    "The score is not the answer. The assumptions are the answer.",
    "This page combines the dashboard's findings into a transparent reasoning model. The goal is not to predict the future perfectly. The goal is to make the tradeoffs visible so the impact can be debated seriously.",
)

st.subheader("Main verdict question")

hero_box(
    "Will the World Cup become development or spectacle?",
    "It becomes development if infrastructure, tourism, jobs, and business opportunities remain useful after 2030. It becomes spectacle if the benefits are temporary, concentrated, image-focused, or disconnected from daily life.",
)

st.divider()


# Metrics
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Benefit Index", f"{benefit_index:.1f}/100")

with col2:
    st.metric("Positive Score", f"{positive_total:.1f}")

with col3:
    st.metric("Negative Score", f"{abs(negative_total):.1f}")

with col4:
    st.metric("Net Score", f"{net_score:.1f}")

st.divider()


# Verdict box
st.subheader("Final verdict")

if verdict_type == "success":
    st.success(verdict)
elif verdict_type == "warning":
    st.warning(verdict)
else:
    st.error(verdict)

col_a, col_b = st.columns(2)

with col_a:
    soft_card(
        "What the model says",
        "The World Cup is potentially beneficial, but conditional. The strongest case comes from tourism, airports, rail, and international visibility.",
    )

with col_b:
    soft_card(
        "What the model warns",
        "The biggest risks are cost-of-living pressure, regional inequality, stadium legacy, temporary jobs, and public spending opportunity cost.",
    )

soft_card(
    "Interpretation",
    "The result is not “World Cup good” or “World Cup bad.” The better conclusion is: the World Cup can become long-term development if planning prioritizes residents, regional spread, and post-event usefulness.",
)

st.divider()


# Scenario section
st.subheader("Three possible futures")

fig_scenarios = px.bar(
    scenario_df,
    x="scenario",
    y="score",
    hover_data=["meaning"],
    title="Scenario View of Long-Term Benefit",
    labels={
        "scenario": "Scenario",
        "score": "Benefit score /100",
    },
)

fig_scenarios.update_yaxes(range=[0, 100])
fig_scenarios = style_plotly_chart(fig_scenarios, height=430)

st.plotly_chart(fig_scenarios, use_container_width=True)

scenario_col_1, scenario_col_2, scenario_col_3 = st.columns(3)

with scenario_col_1:
    soft_card(
        "Best-case scenario",
        "The World Cup accelerates useful infrastructure, repeat tourism, regional development, local business growth, and better mobility.",
    )

with scenario_col_2:
    soft_card(
        "Middle scenario",
        "Tourism and national image improve, but benefits concentrate in major cities and not all households feel the difference.",
    )

with scenario_col_3:
    soft_card(
        "Weak scenario",
        "Spending becomes image-focused, jobs are temporary, stadiums have weak post-event use, and daily-life pressure remains high.",
    )

st.divider()


# Morocco Test
st.subheader("The Morocco Test")

hero_box(
    "Five questions decide whether 2030 becomes a real legacy.",
    "If the answers are mostly yes, the World Cup becomes development. If the answers are mostly no, it becomes spectacle.",
)

st.dataframe(morocco_test, use_container_width=True, hide_index=True)

st.divider()


# Factor chart
st.subheader("Positive and negative factors")

chart_df = df.copy()
chart_df["display_score"] = chart_df["weighted_score"]

fig = px.bar(
    chart_df.sort_values("display_score"),
    x="display_score",
    y="factor",
    color="impact_direction",
    orientation="h",
    title="Weighted Long-Term Impact Scores",
    labels={
        "display_score": "Weighted score",
        "factor": "Factor",
        "impact_direction": "Direction",
    },
)

fig.add_vline(x=0, line_dash="dash")
fig = style_plotly_chart(fig, height=620)

st.plotly_chart(fig, use_container_width=True)

col_c, col_d = st.columns(2)

with col_c:
    soft_card(
        "What pushes the score up",
        "Tourism growth, airport and rail legacy, national image, and small business potential are the strongest positive arguments.",
    )

with col_d:
    soft_card(
        "What pulls the score down",
        "Cost-of-living pressure, regional inequality, public service opportunity cost, and uncertain stadium legacy are the strongest risks.",
    )

st.divider()


# Category summary
st.subheader("Impact by category")

category_df = df.groupby("category", as_index=False)["weighted_score"].sum()

fig_cat = px.bar(
    category_df.sort_values("weighted_score"),
    x="weighted_score",
    y="category",
    orientation="h",
    title="Net Impact by Category",
    labels={
        "weighted_score": "Net weighted score",
        "category": "Category",
    },
)

fig_cat.add_vline(x=0, line_dash="dash")
fig_cat = style_plotly_chart(fig_cat, height=480)

st.plotly_chart(fig_cat, use_container_width=True)

soft_card(
    "Category interpretation",
    "The model suggests infrastructure and tourism are the strongest long-term arguments. Daily-life pressure and regional inequality are the strongest reasons to be cautious.",
)

st.divider()


# Scoring table
st.subheader("Scoring table")

st.dataframe(
    df[
        [
            "factor",
            "category",
            "impact_direction",
            "score",
            "weight",
            "weighted_score",
            "reason",
        ]
    ],
    use_container_width=True,
    hide_index=True,
)

soft_card(
    "Why show the scoring table?",
    "Because the model should be debatable. If someone disagrees with a score, they can see the assumption and change it. That is more honest than pretending the final number is objective truth.",
)

st.divider()


# Conditions for success
st.subheader("What would make the World Cup a real long-term success?")

success_col, failure_col = st.columns(2)

with success_col:
    soft_card(
        "Long-term success would mean",
        "Transport is useful after 2030, tourism keeps growing, small businesses benefit, jobs are not only temporary, host cities improve for residents, and investment spreads beyond already-developed areas.",
    )

with failure_col:
    soft_card(
        "Weak long-term impact would mean",
        "Stadiums become expensive symbols, benefits stay in a few cities, jobs disappear, daily costs remain painful, small businesses are pushed aside, and image improves more than everyday life.",
    )

st.divider()


# Final answer
st.subheader("Answer to the main question")

hero_box(
    "Probably yes — but only conditionally.",
    "The World Cup can support Morocco's long-term development if it accelerates infrastructure, tourism, mobility, and local business growth. But it can also become socially frustrating if investment is too concentrated, too image-focused, or disconnected from daily problems like jobs, rent, groceries, and transport costs.",
)

st.caption(
    "The long-term verdict model is an author-built reasoning framework. Scores summarize the dashboard's evidence and interpretation; they are not official statistics."
)
