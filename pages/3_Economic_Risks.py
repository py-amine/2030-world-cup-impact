import streamlit as st
import pandas as pd
import plotly.express as px
from ui_helpers import load_css, soft_card, hero_box, style_plotly_chart

st.set_page_config(page_title="Economic Risks", layout="wide")
load_css()


# Load data
df = pd.read_csv("data/economic_indicators.csv")


# Calculations
latest_year = df["year"].max()
latest = df[df["year"] == latest_year].iloc[0]

avg_gdp_growth = df["gdp_growth"].mean()
avg_unemployment = df["unemployment"].mean()
avg_investment_growth = df["investment_growth"].mean()
avg_inflation = df["inflation"].mean()

covid_year = df[df["year"] == 2020].iloc[0]
inflation_peak = df.loc[df["inflation"].idxmax()]
unemployment_peak = df.loc[df["unemployment"].idxmax()]

recent_pressure_df = df[df["year"] >= 2020]
avg_recent_inflation = recent_pressure_df["inflation"].mean()
avg_recent_unemployment = recent_pressure_df["unemployment"].mean()


# Header
st.title("Economic Risks")
st.caption(
    "Can Morocco prepare for 2030 without creating long-term financial pressure?"
)

hero_box(
    "The economic question is not only whether GDP grows.",
    "A World Cup can increase investment, tourism, and construction activity. But households experience the economy through groceries, fuel, rent, transport, job stability, and whether public money feels connected to daily life.",
)

st.subheader("Main economic question")

hero_box(
    "Will the World Cup improve daily life, or only macro indicators?",
    "The event becomes economically convincing if investment creates lasting productivity, better mobility, stronger businesses, and better jobs. It becomes weaker if growth looks good on paper while households still feel squeezed.",
)

st.divider()


# Metrics
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(f"GDP Growth {latest_year}", f"{latest['gdp_growth']:.2f}%")

with col2:
    st.metric(f"Unemployment {latest_year}", f"{latest['unemployment']:.2f}%")

with col3:
    st.metric(f"Investment Growth {latest_year}", f"{latest['investment_growth']:.2f}%")

with col4:
    st.metric(f"Inflation {latest_year}", f"{latest['inflation']:.2f}%")

st.divider()


# Household pressure framework
st.subheader("Household-pressure framework")

col_a, col_b = st.columns(2)

with col_a:
    soft_card(
        "Macro success",
        "GDP grows, investment increases, tourism expands, infrastructure projects move faster, and the country gains international visibility.",
    )

    soft_card(
        "Why it matters",
        "Macro success is important because it can support public investment, investor confidence, and national development.",
    )

with col_b:
    soft_card(
        "Household pressure",
        "Groceries, fuel, rent, transport, unemployment, unstable work, and whether ordinary people feel any direct improvement.",
    )

    soft_card(
        "Why it matters more politically",
        "People may not feel GDP growth if daily costs remain painful. Public support depends on whether the event connects to real life.",
    )

st.divider()


# GDP growth chart
st.subheader("GDP growth")

fig_gdp = px.line(
    df,
    x="year",
    y="gdp_growth",
    markers=True,
    title="Morocco GDP Growth",
    labels={"year": "Year", "gdp_growth": "GDP growth (%)"},
)

fig_gdp.add_hline(y=0, line_dash="dash")
fig_gdp.add_vline(
    x=2020,
    line_dash="dash",
    annotation_text="COVID shock",
    annotation_position="top left",
)

fig_gdp.update_xaxes(tickmode="linear", dtick=2)
fig_gdp = style_plotly_chart(fig_gdp)

st.plotly_chart(fig_gdp, use_container_width=True)

col_c, col_d = st.columns(2)

with col_c:
    soft_card(
        "Answer from the data",
        f"From 2010 to 2024, Morocco's average GDP growth in this dataset was about {avg_gdp_growth:.2f}%. The sharpest shock was 2020, when growth fell to {covid_year['gdp_growth']:.2f}%.",
    )

with col_d:
    soft_card(
        "World Cup interpretation",
        "Large event spending is easier to justify when growth is stable. But shocks show why public investment needs to be resilient, not dependent on optimistic assumptions.",
    )

st.divider()


# Unemployment chart
st.subheader("Unemployment and job quality")

fig_unemp = px.line(
    df,
    x="year",
    y="unemployment",
    markers=True,
    title="Morocco Unemployment Rate",
    labels={"year": "Year", "unemployment": "Unemployment (% of labor force)"},
)

fig_unemp.add_vline(
    x=int(unemployment_peak["year"]),
    line_dash="dot",
    annotation_text=f"Peak: {unemployment_peak['unemployment']:.1f}%",
    annotation_position="top left",
)

fig_unemp.update_xaxes(tickmode="linear", dtick=2)
fig_unemp = style_plotly_chart(fig_unemp)

st.plotly_chart(fig_unemp, use_container_width=True)

col_e, col_f = st.columns(2)

with col_e:
    soft_card(
        "Answer from the data",
        f"The average unemployment rate from 2010 to 2024 was about {avg_unemployment:.2f}%. Since 2020, the average was about {avg_recent_unemployment:.2f}%.",
    )

with col_f:
    soft_card(
        "World Cup interpretation",
        "Construction and tourism jobs matter, but the key question is job quality. Temporary work is not the same as long-term employment.",
    )

soft_card(
    "Better question",
    "Instead of asking only “will the World Cup create jobs?”, the stronger question is: what kind of jobs, for whom, for how long, and with what pay?",
)

st.divider()


# Investment growth chart
st.subheader("Investment growth")

fig_inv = px.bar(
    df,
    x="year",
    y="investment_growth",
    title="Gross Fixed Capital Formation Growth",
    labels={"year": "Year", "investment_growth": "Investment growth (%)"},
)

fig_inv.add_hline(y=0, line_dash="dash")
fig_inv.update_xaxes(tickmode="linear", dtick=2)
fig_inv = style_plotly_chart(fig_inv)

st.plotly_chart(fig_inv, use_container_width=True)

col_g, col_h = st.columns(2)

with col_g:
    soft_card(
        "Answer from the data",
        f"Morocco's investment growth was {latest['investment_growth']:.2f}% in {latest_year}. Across 2010–2024, the average was about {avg_investment_growth:.2f}%.",
    )

with col_h:
    soft_card(
        "World Cup interpretation",
        "A strong investment push can be positive if it raises productivity. It is riskier if it mainly serves deadlines, image, or projects with weak everyday use.",
    )

st.divider()


# Inflation chart
st.subheader("Inflation and daily-life pressure")

fig_inf = px.line(
    df,
    x="year",
    y="inflation",
    markers=True,
    title="Inflation, Consumer Prices",
    labels={"year": "Year", "inflation": "Inflation (%)"},
)

fig_inf.add_hline(y=0, line_dash="dash")
fig_inf.add_vline(
    x=int(inflation_peak["year"]),
    line_dash="dot",
    annotation_text=f"Peak: {inflation_peak['inflation']:.1f}%",
    annotation_position="top left",
)

fig_inf.update_xaxes(tickmode="linear", dtick=2)
fig_inf = style_plotly_chart(fig_inf)

st.plotly_chart(fig_inf, use_container_width=True)

col_i, col_j = st.columns(2)

with col_i:
    soft_card(
        "Answer from the data",
        f"Inflation reached {inflation_peak['inflation']:.2f}% in {int(inflation_peak['year'])}. Since 2020, average inflation was about {avg_recent_inflation:.2f}%.",
    )

with col_j:
    soft_card(
        "Why this matters",
        "Even when inflation falls, people may still remember recent price pressure. Grocery, gas, rent, and transport costs shape how citizens judge large public spending.",
    )

soft_card(
    "Household-pressure answer",
    "The World Cup can be economically positive and still feel unfair if households see stadiums, visitors, and global attention while daily expenses remain difficult.",
)

st.divider()


# Who benefits
st.subheader("Who benefits economically?")

benefit_col, left_out_col = st.columns(2)

with benefit_col:
    soft_card(
        "Likely winners",
        "Construction companies, tourism businesses, hotels, transport operators, investors, host cities, and workers who can access event-related jobs.",
    )

with left_out_col:
    soft_card(
        "Risk of being left out",
        "Households facing high prices, workers in temporary jobs, informal workers, non-host regions, and people who do not directly benefit from tourism or construction.",
    )

soft_card(
    "Inclusive economic answer",
    "The economic impact becomes more convincing if World Cup investment improves things people actually use: transport, jobs, public spaces, local businesses, and regional access.",
)

st.divider()


# Opportunity cost
st.subheader("Opportunity cost: what else could money and attention do?")

hero_box(
    "Every large investment has a second question: what is not being funded?",
    "World Cup spending is easier to defend when it overlaps with long-term national needs. It is harder to defend when it feels separate from urgent concerns like prices, jobs, housing, public services, or regional inequality.",
)

col_k, col_l = st.columns(2)

with col_k:
    soft_card(
        "Acceptable opportunity cost",
        "Spending is easier to justify if the projects remain useful after 2030 and support development goals that Morocco already needed.",
    )

with col_l:
    soft_card(
        "Weak opportunity cost",
        "Spending is harder to justify if projects are mainly symbolic, concentrated in a few places, or disconnected from household pressure.",
    )

st.divider()


# Conditions for success
st.subheader("Conditions for long-term economic success")

condition_col_1, condition_col_2 = st.columns(2)

with condition_col_1:
    soft_card(
        "Condition 1: Productive investment",
        "Infrastructure should reduce travel friction, support tourism, improve logistics, and remain useful after the event.",
    )

    soft_card(
        "Condition 2: Better job outcomes",
        "World Cup preparation should create skills, experience, and longer-term opportunities, not only temporary construction or service work.",
    )

with condition_col_2:
    soft_card(
        "Condition 3: Household connection",
        "People need to feel that development improves daily life through transport, local business activity, public spaces, or access to work.",
    )

    soft_card(
        "Condition 4: Fiscal discipline",
        "Spending should be managed so the event does not create long-term pressure without long-term returns.",
    )

st.divider()


# Economic verdict
st.subheader("Economic verdict")

hero_box(
    "The economic case is conditional and household-sensitive.",
    "Morocco can benefit if World Cup investment improves productivity, tourism capacity, mobility, and job quality. But if spending becomes too event-focused while households feel pressure from groceries, fuel, rent, or unstable jobs, the event may be judged as a spectacle rather than development.",
)

st.caption(
    "Source: World Bank World Development Indicators. Indicators used: GDP growth (NY.GDP.MKTP.KD.ZG), unemployment (SL.UEM.TOTL.ZS), gross fixed capital formation growth (NE.GDI.FTOT.KD.ZG), and inflation (FP.CPI.TOTL.ZG)."
)
