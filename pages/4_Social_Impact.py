import streamlit as st
import pandas as pd
import plotly.express as px
from ui_helpers import load_css, soft_card, hero_box, style_plotly_chart

st.set_page_config(page_title="Social Impact", layout="wide")
load_css()


# Load data
df = pd.read_csv("data/social_impact_factors.csv")


# Calculations
avg_benefit = df["benefit_score"].mean()
avg_risk = df["risk_score"].mean()
high_risk_count = len(df[df["risk_score"] >= 7])
positive_count = len(df[df["impact_type"] == "Positive"])
negative_count = len(df[df["impact_type"] == "Negative"])


# Classify social factors
def classify_social_factor(row):
    if row["benefit_score"] >= 7 and row["risk_score"] <= 5:
        return "Strong inclusive potential"
    if row["benefit_score"] >= 6 and row["risk_score"] >= 6:
        return "Promising but unequal"
    if row["benefit_score"] <= 4 and row["risk_score"] >= 7:
        return "High exclusion risk"
    return "Mixed social outcome"


df["social_type"] = df.apply(classify_social_factor, axis=1)

inclusive_count = len(df[df["social_type"] == "Strong inclusive potential"])
exclusion_count = len(df[df["social_type"] == "High exclusion risk"])


# Header
st.title("Social Impact")
st.caption("Who benefits from the World Cup — and who might be left out?")

hero_box(
    "The social question is about distribution.",
    "A World Cup can create pride, jobs, visitors, and public upgrades. But the social value depends on who actually benefits: ordinary households, young workers, small businesses, and non-host regions — or mostly large investors and already-developed cities.",
)

st.subheader("Main social question")

hero_box(
    "Will the World Cup improve everyday life, or mostly improve the national image?",
    "The event becomes socially successful if residents feel real improvements after 2030. It becomes weaker if the benefits are concentrated, temporary, or disconnected from housing, jobs, small businesses, and regional inequality.",
)

st.divider()


# Metrics
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Social Factors", len(df))

with col2:
    st.metric("Average Benefit", f"{avg_benefit:.1f}/10")

with col3:
    st.metric("Average Risk", f"{avg_risk:.1f}/10")

with col4:
    st.metric("High-Risk Factors", high_risk_count)

st.divider()


# Who-benefits framework
st.subheader("Who-benefits framework")

col_a, col_b = st.columns(2)

with col_a:
    soft_card(
        "Visible beneficiaries",
        "Host cities, large hotels, construction firms, transport operators, tourism businesses, sponsors, and investors are the easiest groups to identify.",
    )

    soft_card(
        "Why this matters",
        "If only visible beneficiaries gain, the event may look successful internationally but feel unequal locally.",
    )

with col_b:
    soft_card(
        "Less visible groups",
        "Renters, informal workers, small shops, students, low-income households, non-host regions, and young workers may face more uncertain outcomes.",
    )

    soft_card(
        "Better social question",
        "The stronger question is not only “does Morocco benefit?” but “which Moroccans benefit, and which ones carry the cost?”",
    )

st.divider()


# Social classification
st.subheader("Social outcome classification")

social_counts = df["social_type"].value_counts().reset_index()
social_counts.columns = ["social_type", "count"]

fig_class = px.bar(
    social_counts,
    x="social_type",
    y="count",
    title="Social Factors by Outcome Type",
    labels={
        "social_type": "Social outcome type",
        "count": "Number of factors",
    },
)

fig_class = style_plotly_chart(fig_class, height=430)

st.plotly_chart(fig_class, use_container_width=True)

col_c, col_d = st.columns(2)

with col_c:
    soft_card(
        "Inclusive potential",
        f"{inclusive_count} factors are classified as having strong inclusive potential. These are areas where the World Cup could genuinely improve social outcomes if managed well.",
    )

with col_d:
    soft_card(
        "Exclusion risk",
        f"{exclusion_count} factors are classified as high exclusion risk. These are the areas where benefits may not reach ordinary people.",
    )

st.divider()


# Benefit vs risk scatter
st.subheader("Benefit vs risk map")

fig = px.scatter(
    df,
    x="risk_score",
    y="benefit_score",
    color="social_type",
    size="risk_score",
    hover_name="factor",
    hover_data=["category", "impact_type", "affected_groups"],
    title="Social Impact: Benefit Score vs Risk Score",
    labels={
        "risk_score": "Risk score /10",
        "benefit_score": "Benefit score /10",
        "social_type": "Social outcome",
    },
)

fig.update_xaxes(range=[0, 10])
fig.update_yaxes(range=[0, 10])
fig = style_plotly_chart(fig, height=540)

st.plotly_chart(fig, use_container_width=True)

col_e, col_f = st.columns(2)

with col_e:
    soft_card(
        "Best-case zone",
        "High-benefit and lower-risk factors are the strongest social legacy candidates. These are areas where the event can improve life beyond the tournament.",
    )

with col_f:
    soft_card(
        "Warning zone",
        "Low-benefit and high-risk factors are the most socially fragile. These are the places where the World Cup can feel like spectacle instead of development.",
    )

st.divider()


# Category comparison
st.subheader("Average scores by social category")

category_scores = df.groupby("category", as_index=False)[
    ["benefit_score", "risk_score"]
].mean()

category_long = category_scores.melt(
    id_vars="category",
    value_vars=["benefit_score", "risk_score"],
    var_name="score_type",
    value_name="score",
)

fig_cat = px.bar(
    category_long,
    x="category",
    y="score",
    color="score_type",
    barmode="group",
    title="Average Benefit and Risk Scores by Social Category",
    labels={
        "category": "Category",
        "score": "Average score /10",
        "score_type": "Score type",
    },
)

fig_cat = style_plotly_chart(fig_cat, height=480)

st.plotly_chart(fig_cat, use_container_width=True)

soft_card(
    "Answer from the scoring model",
    "The social picture is mixed. Pride, public-space upgrades, and small business opportunity can be positive. But housing pressure, cost-of-living frustration, image-first urban cleanup, and regional inequality create the strongest social risks.",
)

st.divider()


# Key social questions
st.subheader("Key social questions and answers")

job_col, housing_col = st.columns(2)

with job_col:
    soft_card(
        "Jobs: will work last after 2030?",
        "The World Cup can create jobs in construction, hospitality, transport, and tourism. The answer is positive only if workers gain skills, stable income, or future opportunities beyond the event.",
    )

with housing_col:
    soft_card(
        "Housing: who pays for city popularity?",
        "Host-city upgrades can make places more attractive, but they can also raise rents or encourage short-term rental pressure. The social benefit weakens if residents are priced out.",
    )

business_col, region_col = st.columns(2)

with business_col:
    soft_card(
        "Small businesses: included or pushed aside?",
        "Local cafés, taxis, restaurants, guides, shops, and artisans can benefit from visitors. But this requires planning that includes them, not only large hotels and investors.",
    )

with region_col:
    soft_card(
        "Regions: national event or host-city event?",
        "If investment and tourism stay concentrated in a few cities, the World Cup may widen regional inequality. The benefit is stronger if non-host regions also receive visibility and access.",
    )

st.divider()


# Who benefits table
st.subheader("Who benefits, who carries the risk?")

who_benefits_data = pd.DataFrame(
    {
        "Area": [
            "Tourism",
            "Jobs",
            "Housing",
            "Public spaces",
            "Small businesses",
            "Regional equity",
            "National image",
        ],
        "Likely beneficiaries": [
            "Hotels, airlines, tour operators, host cities",
            "Construction, hospitality, transport, event services",
            "Property owners, developers, short-term rental operators",
            "Residents and visitors if upgrades remain public",
            "Restaurants, cafés, taxis, guides, artisans",
            "Smaller cities and regions if tourism is spread intentionally",
            "General public, football fans, Moroccan diaspora",
        ],
        "Risk groups": [
            "Regions outside the main tourist circuit",
            "Temporary workers, informal workers, young workers",
            "Renters, students, low-income households",
            "Informal vendors, vulnerable groups, excluded neighborhoods",
            "Small operators if large investors dominate",
            "Non-host regions if investment stays concentrated",
            "People who feel image is prioritized over daily needs",
        ],
        "What would make it fairer": [
            "Promote regional routes and local experiences",
            "Link jobs to training and longer-term opportunities",
            "Monitor rent pressure and protect residents",
            "Design upgrades for residents, not only visitors",
            "Give small businesses access to tourism demand",
            "Use the World Cup to connect and promote more regions",
            "Connect national pride to visible daily-life improvements",
        ],
    }
)

st.dataframe(who_benefits_data, use_container_width=True, hide_index=True)

st.divider()


# Highest risks
st.subheader("Highest social risks")

high_risk_df = df.sort_values("risk_score", ascending=False).head(5)

st.dataframe(
    high_risk_df[
        ["factor", "category", "risk_score", "affected_groups", "description"]
    ],
    use_container_width=True,
    hide_index=True,
)

soft_card(
    "Risk interpretation",
    "The biggest social risks are not abstract. They are things people can feel directly: rent pressure, cost-of-living frustration, exclusion of vulnerable groups, and investment concentrated in already-developed areas.",
)

st.divider()


# Conditions for success
st.subheader("Conditions for long-term social success")

condition_col_1, condition_col_2 = st.columns(2)

with condition_col_1:
    soft_card(
        "Condition 1: Residents before visitors",
        "City upgrades should improve daily life for residents after the tournament, not only create a polished image for visitors.",
    )

    soft_card(
        "Condition 2: Small business access",
        "Local businesses need practical ways to benefit from visitors, contracts, routes, platforms, and tourism promotion.",
    )

with condition_col_2:
    soft_card(
        "Condition 3: Housing awareness",
        "Host cities should treat rent pressure and short-term rental pressure as part of World Cup planning.",
    )

    soft_card(
        "Condition 4: Regional spread",
        "A national event should create national opportunity, not only benefits for a few already-developed cities.",
    )

st.divider()


# Social verdict
st.subheader("Social verdict")

hero_box(
    "The social impact is positive only if benefits reach ordinary people.",
    "The World Cup can create pride, jobs, tourism demand, and better urban infrastructure. But socially, it only becomes a long-term success if households, small businesses, young workers, and non-host regions feel some of the benefit after 2030.",
)

st.caption(
    "Sources/context: FIFA confirmed Morocco, Portugal and Spain as 2030 hosts; Morocco's host-city and stadium planning is reported around major cities including Casablanca, Rabat, Marrakech, Tangier, Agadir and Fes. Social-impact scores are author assessments for discussion, not official statistics."
)
