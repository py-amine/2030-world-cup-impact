import streamlit as st


def init_theme():
    if "theme" not in st.session_state:
        st.session_state.theme = "light"


def toggle_theme():
    st.session_state.theme = "dark" if st.session_state.theme == "light" else "light"


def load_css(file_path="styles/custom.css"):
    init_theme()

    with open(file_path, encoding="utf-8") as f:
        css = f.read()

    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)

    st.markdown(
        f'<div id="theme-marker" data-theme="{st.session_state.theme}"></div>',
        unsafe_allow_html=True,
    )


def theme_button():
    init_theme()

    label = "☀️ Light mode" if st.session_state.theme == "dark" else "🌙 Dark mode"

    if st.button(label, key="theme_toggle"):
        toggle_theme()
        st.rerun()


def chart_colors():
    init_theme()

    if st.session_state.theme == "dark":
        return {
            "paper": "#222222",
            "plot": "#222222",
            "font": "#f4f4f4",
            "grid": "#3a3a3a",
        }

    return {
        "paper": "#eeeeee",
        "plot": "#eeeeee",
        "font": "#111111",
        "grid": "#d8d8d8",
    }


def style_plotly_chart(fig, height=460):
    colors = chart_colors()

    fig.update_layout(
        height=height,
        paper_bgcolor=colors["paper"],
        plot_bgcolor=colors["plot"],
        font=dict(color=colors["font"]),
        title_font_size=20,
        margin=dict(l=20, r=20, t=60, b=20),
        legend_title_text="",
    )

    fig.update_xaxes(showgrid=False, zeroline=False)
    fig.update_yaxes(gridcolor=colors["grid"], zeroline=False)

    return fig


def soft_card(title, text):
    st.markdown(
        f"""
        <div class="soft-card">
            <h4>{title}</h4>
            <p>{text}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def hero_box(title, text):
    st.markdown(
        f"""
        <div class="big-hero">
            <h3>{title}</h3>
            <p>{text}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def dashboard_card(title, value, text="", tag=""):
    tag_html = f'<span class="card-tag">{tag}</span>' if tag else ""

    st.markdown(
        f"""
        <div class="dashboard-card">
            <div class="card-topline">
                <span>{title}</span>
                {tag_html}
            </div>
            <h3>{value}</h3>
            <p>{text}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def thesis_card(title, text, eyebrow="Main question"):
    st.markdown(
        f"""
        <div class="thesis-card">
            <div>
                <span class="eyebrow">{eyebrow}</span>
                <h2>{title}</h2>
                <p>{text}</p>
            </div>
            <div class="hero-orb">
                <span>2030</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def mini_nav_card(title, text, number):
    st.markdown(
        f"""
        <div class="mini-nav-card">
            <span>{number}</span>
            <h4>{title}</h4>
            <p>{text}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
