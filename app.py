import streamlit as st
import pandas as pd
import plotly.express as px
from ui_helpers import (
    load_css,
    theme_button,
    dashboard_card,
    mini_nav_card,
    thesis_card,
    soft_card,
    style_plotly_chart,
)

st.set_page_config(page_title="Morocco 2030 Impact", layout="wide")
load_css()


# Page header
header_col, button_col = st.columns([4, 1])

with header_col:
    st.title("Morocco 2030 Impact")
    st.caption(
        "A data + reasoning dashboard about the long-term impact of the 2030 FIFA World Cup on Morocco."
    )

with button_col:
    theme_button()


# Hero and stats
hero_col, stats_col = st.columns([2.3, 1])

with hero_col:
    thesis_card(
        "Will the World Cup actually benefit Morocco long-term?",
        "This dashboard explores tourism, infrastructure, economic risks, social effects, and daily-life pressure to evaluate whether World Cup 2030 creates lasting national value or mostly short-term spectacle.",
        "Main question",
    )

with stats_col:
    dashboard_card(
        "Tourism target",
        "26M",
        "Morocco’s 2030 visitor ambition.",
        "Target",
    )
    dashboard_card(
        "Approach",
        "Data + Reasoning",
        "Charts are combined with interpretation.",
        "Method",
    )

st.divider()


# Core dashboard cards
st.subheader("Project focus")

focus_1, focus_2, focus_3 = st.columns(3)

with focus_1:
    mini_nav_card(
        "Tourism",
        "Can World Cup attention become repeat tourism and regional tourism?",
        "01",
    )

with focus_2:
    mini_nav_card(
        "Infrastructure",
        "Are airports, rail, roads, and stadiums becoming legacy or event-only spending?",
        "02",
    )

with focus_3:
    mini_nav_card(
        "Daily life",
        "Will households feel improvement through jobs, transport, prices, and local opportunity?",
        "03",
    )

focus_4, focus_5, focus_6 = st.columns(3)

with focus_4:
    mini_nav_card(
        "Social impact",
        "Who benefits, who may be left out, and how can gains be more inclusive?",
        "04",
    )

with focus_5:
    mini_nav_card(
        "Verdict",
        "A transparent model weighs long-term opportunity against social and economic risks.",
        "05",
    )

with focus_6:
    mini_nav_card(
        "Sources",
        "The dashboard separates historical data, reported values, targets, and interpretation.",
        "06",
    )

st.divider()


# Summary visual section
st.subheader("Dashboard summary")

summary_df = pd.DataFrame(
    {
        "Area": ["Tourism", "Infrastructure", "Economy", "Social", "Verdict"],
        "Score": [8, 7.5, 5.8, 5.6, 6.4],
        "Type": [
            "Opportunity",
            "Opportunity",
            "Risk balance",
            "Risk balance",
            "Conditional",
        ],
    }
)

chart_col, verdict_col = st.columns([1.25, 1], gap="large")

with chart_col:
    fig = px.line(
        summary_df,
        x="Area",
        y="Score",
        markers=True,
        title="Impact Strength by Area",
        labels={"Score": "Score /10", "Area": ""},
    )

    fig.update_traces(
        line=dict(width=3),
        marker=dict(size=8),
    )

    fig.update_yaxes(range=[0, 10])
    fig.update_xaxes(tickangle=0)

    fig = style_plotly_chart(fig, height=330)

    st.plotly_chart(fig, use_container_width=True)

with verdict_col:
    dashboard_card(
    "Main verdict",
    "Probably yes — conditionally",
    "The World Cup can benefit Morocco long-term if tourism, infrastructure, jobs, and local business gains remain useful after 2030.",
    "Verdict",
    )

    soft_card(
        "The Morocco Test",
        "Will infrastructure still be useful in 2040? Will small businesses benefit? Will jobs last? Will households feel improvement?",
    )

st.divider()


# Thesis ending
thesis_card(
    "Final answer: development is possible, but not guaranteed.",
    "The dashboard’s conclusion is that Morocco has a real opportunity to benefit from the 2030 World Cup, especially through tourism and infrastructure. But the benefit depends on whether investment spreads beyond major cities, supports small businesses, creates lasting jobs, and improves daily life after the event.",
    "Final verdict",
)
