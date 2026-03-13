"""
Quantitative Modeling of Language Decline and Cultural Erosion in India
— Interactive Streamlit Dashboard
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
import os

# ─── Page config ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Language Crisis India · Dashboard",
    page_icon="LC",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Paths ───────────────────────────────────────────────────────────────────
ROOT = Path(__file__).parent
TABLES = ROOT / "outputs" / "tables"
PLOTS = ROOT / "outputs" / "plots"
PROCESSED = ROOT / "data" / "processed"

# ─── Custom CSS ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

/* ── Global ── */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}
.stApp {
    background: linear-gradient(135deg, #0a0a1a 0%, #0d1117 50%, #0a0a1a 100%);
}
header[data-testid="stHeader"] { background: transparent; }

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d1117 0%, #161b22 100%);
    border-right: 1px solid rgba(56,189,248,0.15);
}
section[data-testid="stSidebar"] .stRadio label {
    color: #c9d1d9 !important;
    font-weight: 500;
}

/* ── KPI Card ── */
.kpi-card {
    background: linear-gradient(135deg, rgba(17,24,39,0.95), rgba(30,41,59,0.85));
    border: 1px solid rgba(56,189,248,0.2);
    border-radius: 16px;
    padding: 24px 28px;
    text-align: center;
    box-shadow: 0 4px 24px rgba(0,0,0,0.4), inset 0 1px 0 rgba(255,255,255,0.05);
    transition: transform 0.25s, box-shadow 0.25s;
}
.kpi-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 8px 32px rgba(56,189,248,0.15), inset 0 1px 0 rgba(255,255,255,0.08);
}
.kpi-value {
    font-size: 2.4rem;
    font-weight: 800;
    background: linear-gradient(135deg, #38bdf8, #818cf8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0;
}
.kpi-label {
    color: #8b949e;
    font-size: 0.85rem;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 1.2px;
    margin-top: 8px;
}

/* ── Section header ── */
.section-header {
    font-size: 1.6rem;
    font-weight: 700;
    background: linear-gradient(90deg, #38bdf8, #a78bfa);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 32px 0 16px;
    padding-bottom: 8px;
    border-bottom: 2px solid rgba(56,189,248,0.2);
}
.sub-header {
    color: #8b949e;
    font-size: 0.95rem;
    margin-bottom: 20px;
}

/* ── Glass panel ── */
.glass-panel {
    background: rgba(13,17,23,0.85);
    border: 1px solid rgba(56,189,248,0.12);
    border-radius: 12px;
    padding: 20px;
    backdrop-filter: blur(12px);
    margin-bottom: 16px;
}

/* ── Dataframe styling ── */
.stDataFrame { border-radius: 10px; overflow: hidden; }

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {
    gap: 4px;
    background: rgba(13,17,23,0.6);
    border-radius: 12px;
    padding: 4px;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 8px;
    color: #8b949e;
    font-weight: 500;
}
.stTabs [aria-selected="true"] {
    background: rgba(56,189,248,0.15) !important;
    color: #38bdf8 !important;
}

/* ── Metric tweaks ── */
div[data-testid="stMetricValue"] { color: #e6edf3; }
div[data-testid="stMetricLabel"] { color: #8b949e; }

/* ── fade-in animation ── */
@keyframes fadeUp {
    from { opacity: 0; transform: translateY(16px); }
    to   { opacity: 1; transform: translateY(0); }
}
.fade-in { animation: fadeUp 0.6s ease-out; }
</style>
""", unsafe_allow_html=True)

# ─── Color palette ───────────────────────────────────────────────────────────
PALETTE = ["#38bdf8", "#f472b6", "#facc15", "#a78bfa", "#34d399",
           "#fb923c", "#60a5fa", "#f87171", "#2dd4bf", "#c084fc"]
PLOTLY_TEMPLATE = "plotly_dark"

# ─── Data loading ────────────────────────────────────────────────────────────
@st.cache_data
def load_csv(path):
    return pd.read_csv(path)

@st.cache_data
def load_text(path):
    return Path(path).read_text()

def safe_load(filename, folder=TABLES):
    p = folder / filename
    if p.exists():
        return load_csv(p)
    return pd.DataFrame()

# Load all tables
panel = safe_load("india_language_panel.csv", PROCESSED)
risk_rankings = safe_load("language_risk_rankings.csv")
summary_table = safe_load("language_summary_table.csv")
vulnerability = safe_load("language_vulnerability_index.csv")
forecast = safe_load("forecast_summary.csv")
survival = safe_load("survival_dataset.csv")
rf_preds = safe_load("rf_language_decline_predictions.csv")
cluster_summary = safe_load("cluster_summary.csv")
language_clusters = safe_load("language_clusters.csv")
family_vuln = safe_load("family_vulnerability_summary.csv")
status_vuln = safe_load("scheduled_status_vulnerability.csv")
top_declining = safe_load("top_declining_languages_latest_year.csv")

cox_path = TABLES / "cox_model_summary.txt"
cox_text = load_text(cox_path) if cox_path.exists() else "Not available"

# ─── Helper: KPI card ────────────────────────────────────────────────────────
def kpi(value, label):
    st.markdown(f"""
    <div class="kpi-card fade-in">
        <p class="kpi-value">{value}</p>
        <p class="kpi-label">{label}</p>
    </div>
    """, unsafe_allow_html=True)

def section(title, subtitle=""):
    st.markdown(f'<div class="section-header">{title}</div>', unsafe_allow_html=True)
    if subtitle:
        st.markdown(f'<div class="sub-header">{subtitle}</div>', unsafe_allow_html=True)

def show_plot_image(filename, caption=""):
    p = PLOTS / filename
    if p.exists():
        st.image(str(p), caption=caption, use_container_width=True)
    else:
        st.info(f"Plot not found: {filename}")

# ─── Sidebar navigation ─────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding: 16px 0;">
        <div style="font-size:1.8rem;font-weight:800;background:linear-gradient(135deg,#38bdf8,#818cf8);-webkit-background-clip:text;-webkit-text-fill-color:transparent;letter-spacing:2px;">LC</div>
        <div style="font-size:1.15rem; font-weight:700;
                    background:linear-gradient(90deg,#38bdf8,#a78bfa);
                    -webkit-background-clip:text;-webkit-text-fill-color:transparent;">
            Language Crisis India
        </div>
        <div style="color:#8b949e;font-size:0.75rem;margin-top:4px;">
            Quantitative Modeling Dashboard
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("---")

    page = st.radio(
        "Navigate",
        [
            "Overview",
            "Decline Analysis",
            "Urban Shift & Erosion",
            "Vulnerability Index",
            "Survival Analysis",
            "Forecasting",
            "Random Forest",
            "Clustering",
            "Language Explorer",
        ],
        label_visibility="collapsed",
    )
    st.markdown("---")
    st.markdown(
        '<div style="color:#484f58;font-size:0.7rem;text-align:center;">'
        'Data: Census of India 1971-2011 · UNESCO<br>'
        'Built with Streamlit & Plotly</div>',
        unsafe_allow_html=True,
    )


# ═════════════════════════════════════════════════════════════════════════════
# PAGE: Overview
# ═════════════════════════════════════════════════════════════════════════════
if page == "Overview":
    st.markdown("""
    <div class="fade-in" style="text-align:center;padding:32px 0 8px;">
        <h1 style="font-size:2.6rem;font-weight:800;
            background:linear-gradient(135deg,#38bdf8,#818cf8,#a78bfa);
            -webkit-background-clip:text;-webkit-text-fill-color:transparent;
            margin-bottom:4px;">
            Language Decline &amp; Cultural Erosion in India
        </h1>
        <p style="color:#8b949e;font-size:1.05rem;max-width:720px;margin:0 auto;">
            A quantitative study tracking speaker populations across Indian census
            decades to identify languages at risk of extinction.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # --- KPI row ---
    if not summary_table.empty:
        total_languages = summary_table["language_name_standard"].nunique()
        declining = summary_table[summary_table["overall_pct_change"] < 0].shape[0] if "overall_pct_change" in summary_table.columns else 0
        avg_decline_idx = summary_table["latest_decline_index"].mean() if "latest_decline_index" in summary_table.columns else 0
        top_risk = summary_table.iloc[0]["language_name_standard"] if "language_name_standard" in summary_table.columns else "—"

        c1, c2, c3, c4 = st.columns(4)
        with c1: kpi(total_languages, "Languages Tracked")
        with c2: kpi(declining, "Declining Languages")
        with c3: kpi(f"{avg_decline_idx:.3f}", "Avg Decline Index")
        with c4: kpi(top_risk, "Highest Risk")

    st.markdown("<br>", unsafe_allow_html=True)

    # --- Summary table ---
    section("Language Summary", "Overall statistics for each language across census years")
    if not summary_table.empty:
        search = st.text_input("Search language", "", placeholder="e.g. Ladakhi, Tamil...")
        df_show = summary_table.copy()
        if search:
            df_show = df_show[df_show["language_name_standard"].str.contains(search, case=False, na=False)]
        st.dataframe(
            df_show.style.format({
                "overall_pct_change": "{:.2f}%",
                "latest_decline_index": "{:.4f}",
                "latest_cultural_erosion_score": "{:.4f}",
            }).background_gradient(subset=["latest_decline_index"], cmap="YlOrRd"),
            use_container_width=True,
            height=500,
        )

    # --- Distribution chart ---
    section("Decline Index Distribution")
    if not summary_table.empty and "latest_decline_index" in summary_table.columns:
        fig = px.histogram(
            summary_table, x="latest_decline_index", nbins=30,
            color_discrete_sequence=["#38bdf8"],
            template=PLOTLY_TEMPLATE,
            labels={"latest_decline_index": "Decline Index"},
        )
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font_color="#c9d1d9", bargap=0.05,
            xaxis=dict(gridcolor="rgba(56,189,248,0.08)"),
            yaxis=dict(gridcolor="rgba(56,189,248,0.08)", title="Count"),
        )
        st.plotly_chart(fig, use_container_width=True)


# ═════════════════════════════════════════════════════════════════════════════
# PAGE: Decline Analysis
# ═════════════════════════════════════════════════════════════════════════════
elif page == "Decline Analysis":
    section("Top Declining Languages", "Languages with highest decline index in the latest census year")

    if not top_declining.empty:
        fig = px.bar(
            top_declining.sort_values("decline_index"),
            x="decline_index", y="language_name_standard",
            orientation="h",
            color="decline_index",
            color_continuous_scale=["#34d399", "#facc15", "#f87171"],
            template=PLOTLY_TEMPLATE,
            labels={"decline_index": "Decline Index", "language_name_standard": "Language"},
        )
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font_color="#c9d1d9", height=550, showlegend=False,
            yaxis=dict(autorange="reversed"),
            xaxis=dict(gridcolor="rgba(56,189,248,0.08)"),
            coloraxis_showscale=False,
        )
        st.plotly_chart(fig, use_container_width=True)

    section("Full Risk Rankings", "All language-year records sorted by decline index")
    if not risk_rankings.empty:
        n = st.slider("Number of records to display", 20, len(risk_rankings), 50)
        st.dataframe(
            risk_rankings.head(n).style.format({
                "pct_change": "{:.2f}%",
                "decline_index": "{:.4f}",
                "cultural_erosion_score": "{:.4f}",
            }).background_gradient(subset=["decline_index"], cmap="YlOrRd"),
            use_container_width=True,
            height=500,
        )


# ═════════════════════════════════════════════════════════════════════════════
# PAGE: Urban Shift & Cultural Erosion
# ═════════════════════════════════════════════════════════════════════════════
elif page == "Urban Shift & Erosion":
    col_a, col_b = st.columns(2)

    with col_a:
        section("Cultural Erosion — Top 15")
        if not panel.empty and "cultural_erosion_score" in panel.columns:
            latest_year = panel["census_year"].max()
            top_erosion = (
                panel[panel["census_year"] == latest_year]
                .nlargest(15, "cultural_erosion_score")
            )
            fig = px.bar(
                top_erosion.sort_values("cultural_erosion_score"),
                x="cultural_erosion_score", y="language_name_standard",
                orientation="h", color_discrete_sequence=["#f472b6"],
                template=PLOTLY_TEMPLATE,
                labels={"cultural_erosion_score": "Erosion Score", "language_name_standard": ""},
            )
            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                font_color="#c9d1d9", height=520, showlegend=False,
                xaxis=dict(gridcolor="rgba(56,189,248,0.08)"),
            )
            st.plotly_chart(fig, use_container_width=True)

    with col_b:
        section("Urban Share Increase — Top 15")
        if not panel.empty and "urban_share_change" in panel.columns:
            latest_year = panel["census_year"].max()
            urban_shift = (
                panel[(panel["census_year"] == latest_year) & panel["urban_share_change"].notna()]
                .nlargest(15, "urban_share_change")
            )
            fig = px.bar(
                urban_shift.sort_values("urban_share_change"),
                x="urban_share_change", y="language_name_standard",
                orientation="h", color_discrete_sequence=["#facc15"],
                template=PLOTLY_TEMPLATE,
                labels={"urban_share_change": "Urban Share Δ", "language_name_standard": ""},
            )
            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                font_color="#c9d1d9", height=520, showlegend=False,
                xaxis=dict(gridcolor="rgba(56,189,248,0.08)"),
            )
            st.plotly_chart(fig, use_container_width=True)


# ═════════════════════════════════════════════════════════════════════════════
# PAGE: Vulnerability Index
# ═════════════════════════════════════════════════════════════════════════════
elif page == "Vulnerability Index":
    section("Vulnerability vs Speaker Base",
            "Bubble size reflects UNESCO severity score")

    if not vulnerability.empty:
        fig = px.scatter(
            vulnerability,
            x="initial_speakers", y="vulnerability_index",
            size=vulnerability["severity_score"].clip(lower=0.3),
            color="language_family",
            hover_name="language_name_standard",
            log_x=True,
            color_discrete_sequence=PALETTE,
            template=PLOTLY_TEMPLATE,
            labels={
                "initial_speakers": "Initial Speakers (log)",
                "vulnerability_index": "Vulnerability Index",
                "language_family": "Language Family",
            },
        )
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font_color="#c9d1d9", height=560,
            xaxis=dict(gridcolor="rgba(56,189,248,0.08)"),
            yaxis=dict(gridcolor="rgba(56,189,248,0.08)"),
            legend=dict(bgcolor="rgba(0,0,0,0)"),
        )
        st.plotly_chart(fig, use_container_width=True)

    c1, c2 = st.columns(2)
    with c1:
        section("Vulnerability by Language Family")
        if not family_vuln.empty:
            fig = px.bar(
                family_vuln.sort_values("avg_vulnerability"),
                x="avg_vulnerability", y="language_family",
                orientation="h", color_discrete_sequence=["#a78bfa"],
                template=PLOTLY_TEMPLATE,
                labels={"avg_vulnerability": "Avg Vulnerability", "language_family": ""},
            )
            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                font_color="#c9d1d9", height=380, showlegend=False,
                xaxis=dict(gridcolor="rgba(56,189,248,0.08)"),
            )
            st.plotly_chart(fig, use_container_width=True)

    with c2:
        section("Vulnerability by Scheduled Status")
        if not vulnerability.empty and "scheduled_status" in vulnerability.columns:
            fig = px.box(
                vulnerability, x="scheduled_status", y="vulnerability_index",
                color="scheduled_status", color_discrete_sequence=PALETTE,
                template=PLOTLY_TEMPLATE,
                labels={"scheduled_status": "Status", "vulnerability_index": "Vulnerability Index"},
            )
            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                font_color="#c9d1d9", height=380, showlegend=False,
                xaxis=dict(gridcolor="rgba(56,189,248,0.08)"),
                yaxis=dict(gridcolor="rgba(56,189,248,0.08)"),
            )
            st.plotly_chart(fig, use_container_width=True)

    section("Full Vulnerability Index Table")
    if not vulnerability.empty:
        cols_show = ["language_name_standard", "initial_speakers", "final_speakers",
                     "overall_decline", "vulnerability_index", "language_family",
                     "scheduled_status", "severity_score"]
        cols_show = [c for c in cols_show if c in vulnerability.columns]
        st.dataframe(
            vulnerability[cols_show].style.format({
                "overall_decline": "{:.2f}%",
                "vulnerability_index": "{:.4f}",
            }).background_gradient(subset=["vulnerability_index"], cmap="YlOrRd"),
            use_container_width=True, height=450,
        )


# ═════════════════════════════════════════════════════════════════════════════
# PAGE: Survival Analysis
# ═════════════════════════════════════════════════════════════════════════════
elif page == "Survival Analysis":
    section("Kaplan-Meier Survival Curve",
            "Probability of a language surviving over time")
    show_plot_image("kaplan_meier_survival_curve.png", "Kaplan-Meier Survival Curve")

    section("Cox Proportional Hazards Model")
    st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
    st.code(cox_text, language="text")
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="glass-panel fade-in" style="margin-top:12px;">
        <h4 style="color:#38bdf8;margin:0 0 8px;">Key Findings</h4>
        <ul style="color:#c9d1d9;line-height:1.8;">
            <li><b>log(initial_speakers)</b>: coeff = −0.704 → Languages with larger initial
                speaker bases have <em>significantly lower</em> hazard (p &lt; 0.001).</li>
            <li><b>severity_score</b>: coeff = +1.336 → Higher UNESCO severity
                <em>increases</em> the hazard of reaching the critical threshold (p = 0.034).</li>
            <li><b>Concordance = 0.886</b> → Excellent model discriminative ability.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    section("Survival Dataset")
    if not survival.empty:
        st.dataframe(
            survival.style.format({
                "overall_pct_change": "{:.2f}%",
            }),
            use_container_width=True, height=400,
        )


# ═════════════════════════════════════════════════════════════════════════════
# PAGE: Forecasting
# ═════════════════════════════════════════════════════════════════════════════
elif page == "Forecasting":
    section("Speaker Count Forecasts",
            "ETS-based forecasts for the 5 languages with steepest average decline")

    if not forecast.empty:
        # Summary table
        st.dataframe(
            forecast.style.format({"forecast_speakers": "{:,.0f}"}),
            use_container_width=True,
        )
        st.markdown("<br>", unsafe_allow_html=True)

        # Individual forecast plots
        forecast_langs = forecast["language_name_standard"].unique()
        tabs = st.tabs([lang for lang in forecast_langs])
        for tab, lang in zip(tabs, forecast_langs):
            with tab:
                safe_name = lang.replace(" ", "_").replace("/", "_")
                # try multiple naming conventions
                for candidate in [f"forecast_{safe_name}.png",
                                  f"forecast_{lang.replace(' ','_')}.png"]:
                    p = PLOTS / candidate
                    if p.exists():
                        st.image(str(p), caption=f"Forecast — {lang}", use_container_width=True)
                        break
                else:
                    st.info(f"Forecast plot for **{lang}** not found in outputs/plots/")

                # Show this language's forecast data
                lang_fc = forecast[forecast["language_name_standard"] == lang]
                fig = px.line(
                    lang_fc, x="future_period", y="forecast_speakers",
                    markers=True, color_discrete_sequence=["#38bdf8"],
                    template=PLOTLY_TEMPLATE,
                    labels={"future_period": "Future Period", "forecast_speakers": "Forecasted Speakers"},
                )
                fig.update_layout(
                    paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                    font_color="#c9d1d9", height=320,
                    xaxis=dict(gridcolor="rgba(56,189,248,0.08)", dtick=1),
                    yaxis=dict(gridcolor="rgba(56,189,248,0.08)"),
                )
                st.plotly_chart(fig, use_container_width=True)


# ═════════════════════════════════════════════════════════════════════════════
# PAGE: Random Forest
# ═════════════════════════════════════════════════════════════════════════════
elif page == "Random Forest":
    section("Feature Importance", "Variable importance from the Random Forest classifier")
    show_plot_image("rf_feature_importance.png", "Random Forest Feature Importance")

    section("Top Languages Predicted to Decline")
    if not rf_preds.empty and "decline_probability" in rf_preds.columns:
        top_rf = rf_preds.nlargest(20, "decline_probability")
        fig = px.bar(
            top_rf.sort_values("decline_probability"),
            x="decline_probability", y="language_name_standard",
            orientation="h",
            color="decline_probability",
            color_continuous_scale=["#34d399", "#facc15", "#f87171"],
            template=PLOTLY_TEMPLATE,
            labels={"decline_probability": "Decline Probability", "language_name_standard": ""},
        )
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font_color="#c9d1d9", height=600, showlegend=False,
            yaxis=dict(autorange="reversed"),
            xaxis=dict(gridcolor="rgba(56,189,248,0.08)"),
            coloraxis_showscale=False,
        )
        st.plotly_chart(fig, use_container_width=True)

    section("Full Predictions Table")
    if not rf_preds.empty:
        cols_show = ["language_name_standard", "initial_speakers", "final_speakers",
                     "avg_decline", "overall_decline", "severity_score",
                     "language_family", "scheduled_status",
                     "predicted_decline", "decline_probability"]
        cols_show = [c for c in cols_show if c in rf_preds.columns]
        st.dataframe(
            rf_preds[cols_show].sort_values("decline_probability", ascending=False)
            .style.format({
                "avg_decline": "{:.2f}",
                "overall_decline": "{:.2f}%",
                "decline_probability": "{:.3f}",
            }).background_gradient(subset=["decline_probability"], cmap="YlOrRd"),
            use_container_width=True, height=450,
        )


# ═════════════════════════════════════════════════════════════════════════════
# PAGE: Clustering
# ═════════════════════════════════════════════════════════════════════════════
elif page == "Clustering":
    section("K-Means Clustering of Languages",
            "Languages grouped by decline patterns into 4 clusters")

    # Cluster summary cards
    if not cluster_summary.empty:
        cols = st.columns(len(cluster_summary))
        cluster_colors = ["#38bdf8", "#f472b6", "#facc15", "#a78bfa"]
        for i, (_, row) in enumerate(cluster_summary.iterrows()):
            with cols[i]:
                color = cluster_colors[i % len(cluster_colors)]
                st.markdown(f"""
                <div class="kpi-card fade-in" style="border-color:{color}40;">
                    <p class="kpi-value" style="font-size:1.6rem;
                        background:linear-gradient(135deg,{color},{color}cc);
                        -webkit-background-clip:text;-webkit-text-fill-color:transparent;">
                        Cluster {int(row['cluster'])}
                    </p>
                    <p class="kpi-label">{int(row['n_languages'])} languages</p>
                    <div style="color:#8b949e;font-size:0.78rem;margin-top:8px;text-align:left;">
                        Avg decline: {row['mean_overall_decline']:.1f}%<br>
                        Avg rural: {row['mean_rural_share']:.1%}<br>
                        Avg severity: {row['mean_severity']:.2f}
                    </div>
                </div>
                """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    show_plot_image("language_clusters.png", "Cluster Visualization (PCA space)")
    show_plot_image("cluster_elbow_method.png", "Elbow Method — Optimal k")

    section("Languages per Cluster")
    if not language_clusters.empty:
        selected_cluster = st.selectbox(
            "Select cluster",
            sorted(language_clusters["cluster"].unique()),
        )
        st.dataframe(
            language_clusters[language_clusters["cluster"] == selected_cluster]
            .style.format({
                "overall_decline": "{:.2f}%",
                "avg_decline": "{:.2f}",
                "rural_share": "{:.2%}",
                "urban_share": "{:.2%}",
            }),
            use_container_width=True, height=400,
        )


# ═════════════════════════════════════════════════════════════════════════════
# PAGE: Language Explorer
# ═════════════════════════════════════════════════════════════════════════════
elif page == "Language Explorer":
    section("Language Deep-Dive", "Select a language to explore its trajectory")

    if not panel.empty:
        all_langs = sorted(panel["language_name_standard"].dropna().unique())
        selected = st.selectbox("Choose a language", all_langs, index=all_langs.index("Ladakhi") if "Ladakhi" in all_langs else 0)

        lang_data = panel[panel["language_name_standard"] == selected].sort_values("census_year")

        if lang_data.empty:
            st.warning("No data found for this language.")
        else:
            # --- Info cards ---
            latest = lang_data.iloc[-1]
            earliest = lang_data.iloc[0]

            c1, c2, c3, c4 = st.columns(4)
            with c1:
                kpi(f"{int(latest.get('speaker_count', 0)):,}", "Latest Speaker Count")
            with c2:
                pct = latest.get("pct_change", None)
                kpi(f"{pct:.1f}%" if pd.notna(pct) else "—", "Latest % Change")
            with c3:
                kpi(f"{latest.get('decline_index', 0):.4f}", "Decline Index")
            with c4:
                fam = latest.get("language_family", "Unknown")
                kpi(str(fam), "Language Family")

            st.markdown("<br>", unsafe_allow_html=True)

            # --- Speaker count time series ---
            section(f"Speaker Count Over Time — {selected}")
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=lang_data["census_year"], y=lang_data["speaker_count"],
                mode="lines+markers", name="Total",
                line=dict(color="#38bdf8", width=3),
                marker=dict(size=10),
            ))
            if "rural_speaker_count" in lang_data.columns:
                fig.add_trace(go.Scatter(
                    x=lang_data["census_year"], y=lang_data["rural_speaker_count"],
                    mode="lines+markers", name="Rural",
                    line=dict(color="#34d399", width=2, dash="dash"),
                    marker=dict(size=7),
                ))
            if "urban_speaker_count" in lang_data.columns:
                fig.add_trace(go.Scatter(
                    x=lang_data["census_year"], y=lang_data["urban_speaker_count"],
                    mode="lines+markers", name="Urban",
                    line=dict(color="#facc15", width=2, dash="dot"),
                    marker=dict(size=7),
                ))
            fig.update_layout(
                template=PLOTLY_TEMPLATE,
                paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                font_color="#c9d1d9", height=420,
                xaxis=dict(title="Census Year", gridcolor="rgba(56,189,248,0.08)", dtick=10),
                yaxis=dict(title="Speakers", gridcolor="rgba(56,189,248,0.08)"),
                legend=dict(bgcolor="rgba(0,0,0,0)"),
            )
            st.plotly_chart(fig, use_container_width=True)

            # --- Rural / Urban share ---
            if "rural_share" in lang_data.columns:
                section(f"Rural vs Urban Share — {selected}")
                share_data = lang_data[["census_year", "rural_share", "urban_share"]].dropna()
                if not share_data.empty:
                    fig = go.Figure()
                    fig.add_trace(go.Bar(
                        x=share_data["census_year"], y=share_data["rural_share"],
                        name="Rural", marker_color="#34d399",
                    ))
                    fig.add_trace(go.Bar(
                        x=share_data["census_year"], y=share_data["urban_share"],
                        name="Urban", marker_color="#facc15",
                    ))
                    fig.update_layout(
                        barmode="stack", template=PLOTLY_TEMPLATE,
                        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                        font_color="#c9d1d9", height=360,
                        xaxis=dict(title="Census Year", gridcolor="rgba(56,189,248,0.08)", dtick=10),
                        yaxis=dict(title="Share", gridcolor="rgba(56,189,248,0.08)", tickformat=".0%"),
                        legend=dict(bgcolor="rgba(0,0,0,0)"),
                    )
                    st.plotly_chart(fig, use_container_width=True)

            # --- Risk scores over time ---
            scores_cols = ["decline_index", "cultural_erosion_score"]
            scores_available = [c for c in scores_cols if c in lang_data.columns]
            if scores_available:
                section(f"Risk Scores Over Time — {selected}")
                fig = go.Figure()
                colors = {"decline_index": "#f87171", "cultural_erosion_score": "#f472b6"}
                names = {"decline_index": "Decline Index", "cultural_erosion_score": "Cultural Erosion"}
                for col in scores_available:
                    fig.add_trace(go.Scatter(
                        x=lang_data["census_year"], y=lang_data[col],
                        mode="lines+markers", name=names.get(col, col),
                        line=dict(color=colors.get(col, "#38bdf8"), width=2.5),
                        marker=dict(size=8),
                    ))
                fig.update_layout(
                    template=PLOTLY_TEMPLATE,
                    paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                    font_color="#c9d1d9", height=360,
                    xaxis=dict(title="Census Year", gridcolor="rgba(56,189,248,0.08)", dtick=10),
                    yaxis=dict(title="Score", gridcolor="rgba(56,189,248,0.08)"),
                    legend=dict(bgcolor="rgba(0,0,0,0)"),
                )
                st.plotly_chart(fig, use_container_width=True)

            # --- Vulnerability entry ---
            if not vulnerability.empty:
                v_row = vulnerability[vulnerability["language_name_standard"] == selected]
                if not v_row.empty:
                    section(f"Vulnerability Profile — {selected}")
                    v = v_row.iloc[0]
                    c1, c2, c3 = st.columns(3)
                    with c1:
                        kpi(f"{v.get('vulnerability_index', 0):.4f}", "Vulnerability Index")
                    with c2:
                        kpi(f"{v.get('overall_decline', 0):.1f}%", "Overall Decline")
                    with c3:
                        kpi(f"{v.get('severity_score', 0):.0f}", "UNESCO Severity")

            # --- RF prediction ---
            if not rf_preds.empty:
                rf_row = rf_preds[rf_preds["language_name_standard"] == selected]
                if not rf_row.empty:
                    section(f"Random Forest Prediction — {selected}")
                    r = rf_row.iloc[0]
                    c1, c2 = st.columns(2)
                    with c1:
                        pred = r.get("predicted_decline", "—")
                        label = "At Risk" if str(pred) == "1" else "Stable"
                        color = "#f87171" if str(pred) == "1" else "#34d399"
                        st.markdown(f"""
                        <div class="kpi-card" style="border-color:{color}40;">
                            <p class="kpi-value" style="font-size:1.6rem;
                                background:{color};-webkit-background-clip:text;
                                -webkit-text-fill-color:transparent;">{label}</p>
                            <p class="kpi-label">Predicted Status</p>
                        </div>
                        """, unsafe_allow_html=True)
                    with c2:
                        kpi(f"{r.get('decline_probability', 0):.1%}", "Decline Probability")

            # --- Census data table ---
            section(f"Census Records — {selected}")
            display_cols = ["census_year", "speaker_count", "male_speakers", "female_speakers",
                            "rural_speaker_count", "urban_speaker_count", "pct_change",
                            "decline_index", "cultural_erosion_score", "high_risk_flag"]
            display_cols = [c for c in display_cols if c in lang_data.columns]
            st.dataframe(
                lang_data[display_cols].style.format({
                    "speaker_count": "{:,.0f}",
                    "male_speakers": "{:,.0f}",
                    "female_speakers": "{:,.0f}",
                    "rural_speaker_count": "{:,.0f}",
                    "urban_speaker_count": "{:,.0f}",
                    "pct_change": "{:.2f}%",
                    "decline_index": "{:.4f}",
                    "cultural_erosion_score": "{:.4f}",
                }),
                use_container_width=True,
            )
