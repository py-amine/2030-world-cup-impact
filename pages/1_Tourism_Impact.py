import streamlit as st
import pandas as pd
import plotly.express as px
from ui_helpers import load_css, soft_card, hero_box, style_plotly_chart

st.set_page_config(page_title="Tourism Impact", layout="wide")
load_css()


# Load data
df = pd.read_csv("data/tourism_morocco.csv")

df["tourists_millions"] = df["tourists"] / 1_000_000
df["yearly_change"] = df["tourists"].diff()
df["yearly_change_millions"] = df["yearly_change"] / 1_000_000
df["yearly_change_percent"] = df["tourists"].pct_change() * 100

historical_df = df[df["data_type"] != "Target"].copy()


# Calculations
arrivals_1995 = df.loc[df["year"] == 1995, "tourists"].iloc[0]
arrivals_2019 = df.loc[df["year"] == 2019, "tourists"].iloc[0]
arrivals_2020 = df.loc[df["year"] == 2020, "tourists"].iloc[0]
arrivals_2024 = df.loc[df["year"] == 2024, "tourists"].iloc[0]
target_2030 = df.loc[df["year"] == 2030, "tourists"].iloc[0]

growth_1995_2019 = ((arrivals_2019 - arrivals_1995) / arrivals_1995) * 100
covid_drop = ((arrivals_2020 - arrivals_2019) / arrivals_2019) * 100
growth_2019_2024 = ((arrivals_2024 - arrivals_2019) / arrivals_2019) * 100
needed_growth_2024_2030 = ((target_2030 - arrivals_2024) / arrivals_2024) * 100

pre_covid_df = df[(df["year"] < 2020) & (df["data_type"] == "Historical")]
avg_annual_growth = pre_covid_df["yearly_change_percent"].dropna().mean()
progress = arrivals_2024 / target_2030


# Header
st.title("Tourism Impact")
st.caption(
    "Can the 2030 World Cup turn temporary attention into long-term tourism growth?"
)

hero_box(
    "Tourism is the clearest opportunity — but not automatically a legacy.",
    "The World Cup can bring attention, visitors, and global visibility. But tourism only becomes a long-term benefit if Morocco turns that attention into repeat visits, regional tourism, local business income, and year-round demand.",
)


# Main answer
st.subheader("Main tourism question")

hero_box(
    "Will the World Cup create lasting tourism growth?",
    "Probably yes, but only if the tournament is used as a launchpad rather than a one-month spike. Morocco already has strong tourism momentum, so the real challenge is not attracting visitors once — it is making them return, spend locally, and explore beyond the most famous cities.",
)

st.divider()


# Metrics
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("1995 Arrivals", f"{arrivals_1995 / 1_000_000:.2f}M")

with col2:
    st.metric("2019 Arrivals", f"{arrivals_2019 / 1_000_000:.2f}M")

with col3:
    st.metric("2024 Arrivals", f"{arrivals_2024 / 1_000_000:.1f}M")

with col4:
    st.metric("2030 Target", f"{target_2030 / 1_000_000:.0f}M")

st.divider()


# Main tourism chart
st.subheader("Tourism arrivals and 2030 target")

fig = px.line(
    df,
    x="year",
    y="tourists_millions",
    markers=True,
    color="data_type",
    title="International Tourist Arrivals in Morocco + 2030 Target",
    labels={
        "year": "Year",
        "tourists_millions": "Tourist arrivals (millions)",
        "data_type": "Data type",
    },
)

fig.add_vline(
    x=2020,
    line_dash="dash",
    annotation_text="COVID shock",
    annotation_position="top left",
)

fig.add_vline(
    x=2030,
    line_dash="dot",
    annotation_text="2030 target",
    annotation_position="top right",
)

fig.update_xaxes(tickmode="linear", dtick=5)
fig = style_plotly_chart(fig, height=520)

st.plotly_chart(fig, use_container_width=True)

col_a, col_b = st.columns(2)

with col_a:
    soft_card(
        "Answer from the data",
        f"Morocco was already growing before the World Cup. Tourist arrivals increased from {arrivals_1995 / 1_000_000:.2f}M in 1995 to {arrivals_2019 / 1_000_000:.2f}M in 2019, a rise of about {growth_1995_2019:.1f}%.",
    )

with col_b:
    soft_card(
        "What 2030 requires",
        f"Morocco reached about {arrivals_2024 / 1_000_000:.1f}M visitors in 2024. To reach the 26M target by 2030, arrivals need to grow by about {needed_growth_2024_2030:.1f}% from 2024.",
    )

soft_card(
    "Interpretation",
    "The World Cup is not creating Moroccan tourism from nothing. It is arriving at a moment where tourism has already recovered strongly. That makes the opportunity real, but also raises expectations.",
)

st.divider()


# Yearly change chart
st.subheader("Was tourism growth stable?")

change_df = historical_df.dropna(subset=["yearly_change_millions"])

fig_change = px.bar(
    change_df,
    x="year",
    y="yearly_change_millions",
    color="data_type",
    title="Yearly Change in Tourist Arrivals",
    labels={
        "year": "Year",
        "yearly_change_millions": "Change in arrivals (millions)",
        "data_type": "Data type",
    },
)

fig_change.update_xaxes(tickmode="linear", dtick=5)
fig_change = style_plotly_chart(fig_change, height=450)

st.plotly_chart(fig_change, use_container_width=True)

col_c, col_d = st.columns(2)

with col_c:
    soft_card(
        "Answer",
        f"Before COVID, Morocco's average annual tourism growth in the historical period was about {avg_annual_growth:.2f}%. That suggests the sector had long-term momentum, not just isolated jumps.",
    )

with col_d:
    soft_card(
        "Why it matters",
        "A World Cup tourism spike is less impressive if arrivals fall back after the event. The real test is whether Morocco can keep growing after global attention fades.",
    )

st.divider()


# Quality of tourism
st.subheader("The quality of tourism growth")

hero_box(
    "More tourists is not enough. Better tourism matters more.",
    "A larger number of arrivals looks good on a chart, but long-term benefit depends on the quality of that growth: who earns from it, where it happens, and whether it lasts.",
)

quality_col_1, quality_col_2 = st.columns(2)

with quality_col_1:
    soft_card(
        "Good tourism growth",
        "Repeat visitors, longer stays, year-round demand, local spending, and tourism that spreads beyond the obvious destinations.",
    )

    soft_card(
        "Strong legacy sign",
        "Visitors return after the tournament because they associate Morocco with a good travel experience, not only with football.",
    )

with quality_col_2:
    soft_card(
        "Weak tourism growth",
        "A short tournament spike, crowded host cities, inflated prices, and benefits captured mostly by large hotels or international operators.",
    )

    soft_card(
        "Weak legacy sign",
        "Arrivals rise during the World Cup but do not create lasting demand, local income, or regional tourism growth.",
    )

st.divider()


# Who benefits
st.subheader("Who benefits from tourism growth?")

benefit_col, left_out_col = st.columns(2)

with benefit_col:
    soft_card(
        "Likely winners",
        "Hotels, airlines, tour operators, restaurants, taxis, guides, host cities, and businesses already connected to tourism.",
    )

with left_out_col:
    soft_card(
        "Risk of being left out",
        "Small towns, informal workers, small shops outside tourist zones, and regions that do not receive enough promotion or infrastructure.",
    )

soft_card(
    "Inclusive tourism answer",
    "Tourism becomes more inclusive if Morocco actively connects World Cup visitors to local businesses, smaller cities, cultural routes, and regions beyond the main host destinations.",
)

st.divider()


# 2030 target section
st.subheader("Can Morocco reach 26M tourists by 2030?")

st.progress(progress)

soft_card(
    "Current progress",
    f"Morocco is currently at about {progress * 100:.1f}% of the 2030 tourism target, based on the 2024 record of 17.4M visitors.",
)

col_e, col_f = st.columns(2)

with col_e:
    soft_card(
        "Why it could work",
        "Morocco has already recovered above pre-COVID levels, the World Cup gives global visibility, and airport or transport upgrades can make travel easier.",
    )

with col_f:
    soft_card(
        "Why it may not be enough",
        "The World Cup alone cannot guarantee lasting tourism growth. If prices rise too much, benefits stay concentrated, or visitors do not return, the long-term effect may be weaker.",
    )

st.divider()


# Conditions for success
st.subheader("Conditions for long-term tourism success")

condition_col_1, condition_col_2 = st.columns(2)

with condition_col_1:
    soft_card(
        "Condition 1: Repeat tourism",
        "The tournament should make visitors want to come back later, not just attend matches once.",
    )

    soft_card(
        "Condition 2: Regional spread",
        "Tourism gains should reach more than Marrakech, Casablanca, Rabat, Tangier and Agadir.",
    )

with condition_col_2:
    soft_card(
        "Condition 3: Local business inclusion",
        "Small businesses, guides, restaurants, taxis, artisans, and local operators need access to the new demand.",
    )

    soft_card(
        "Condition 4: Affordability",
        "If the event makes travel or local life feel overpriced, it can damage repeat tourism and public support.",
    )

st.divider()


# Tourism verdict
st.subheader("Tourism verdict")

hero_box(
    "Tourism impact is likely positive, but the quality of growth decides the legacy.",
    "The data suggests Morocco has a strong tourism base and a realistic opportunity to use the World Cup as an accelerator. But the best outcome is not simply more visitors. The best outcome is repeat tourism, regional tourism, local spending, and tourism infrastructure that remains useful after 2030.",
)

st.caption(
    "Sources: World Bank World Development Indicators for 1995–2020 historical data; Moroccan Ministry of Tourism / Reuters reporting for 2023–2024 records and the 2030 target."
)
