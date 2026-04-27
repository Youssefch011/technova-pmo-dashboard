import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Technova Project Prioritization", layout="wide")

st.title("Technova Project Prioritization Dashboard")
st.markdown(
    "Explore project cost, ROI, risk, and strategic alignment with interactive, colorful visualizations."
)

@st.cache_data
def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["Total_Score"] = df["Total_Score"].astype(float)
    df["Cost_M"] = df["Cost_M"].astype(float)
    df["ROI_Perc"] = df["ROI_Perc"].astype(float)
    df["Rank"] = df["Rank"].astype(int)
    return df

csv_path = "Technova_Project_Prioritization.csv"
df = load_data(csv_path)

with st.sidebar:
    st.header("Filter projects")
    risk_filter = st.multiselect("Risk", options=df["Risk"].unique(), default=df["Risk"].unique())
    alignment_filter = st.multiselect(
        "Strategic Alignment", options=df["Strategic_Alignment"].unique(), default=df["Strategic_Alignment"].unique()
    )
    urgency_filter = st.multiselect("Urgency", options=df["Urgency"].unique(), default=df["Urgency"].unique())
    roi_range = st.slider("ROI % range", min_value=int(df["ROI_Perc"].min()), max_value=int(df["ROI_Perc"].max()), value=(int(df["ROI_Perc"].min()), int(df["ROI_Perc"].max())))
    cost_range = st.slider("Cost (M) range", min_value=int(df["Cost_M"].min()), max_value=int(df["Cost_M"].max()), value=(int(df["Cost_M"].min()), int(df["Cost_M"].max())))

filtered_df = df[
    df["Risk"].isin(risk_filter)
    & df["Strategic_Alignment"].isin(alignment_filter)
    & df["Urgency"].isin(urgency_filter)
    & df["ROI_Perc"].between(*roi_range)
    & df["Cost_M"].between(*cost_range)
]

st.subheader("Key statistics")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Projects", len(filtered_df))
col2.metric("Average ROI %", f"{filtered_df['ROI_Perc'].mean():.1f}")
col3.metric("Average Cost (M)", f"{filtered_df['Cost_M'].mean():.2f}")
col4.metric("Average Total Score", f"{filtered_df['Total_Score'].mean():.2f}")

st.markdown("---")

st.subheader("Project Ranking & Performance")
bar_fig = px.bar(
    filtered_df.sort_values("Rank"),
    x="Project",
    y="Total_Score",
    color="Risk",
    hover_data=["Cost_M", "ROI_Perc", "Strategic_Alignment", "Urgency", "Rank"],
    color_discrete_sequence=px.colors.qualitative.Bold,
)
bar_fig.update_layout(xaxis_title="Project", yaxis_title="Total Score", legend_title_text="Risk")
st.plotly_chart(bar_fig, use_container_width=True)

col1, col2 = st.columns(2)
with col1:
    st.subheader("ROI vs Cost")
    scatter_fig = px.scatter(
        filtered_df,
        x="Cost_M",
        y="ROI_Perc",
        color="Urgency",
        size="Total_Score",
        hover_name="Project",
        size_max=35,
        color_discrete_sequence=px.colors.qualitative.Set2,
    )
    scatter_fig.update_layout(xaxis_title="Cost (M)", yaxis_title="ROI (%)", legend_title_text="Urgency")
    st.plotly_chart(scatter_fig, use_container_width=True)

with col2:
    st.subheader("Strategic Alignment & Risk Breakdown")
    sunburst_fig = px.sunburst(
        filtered_df,
        path=["Risk", "Strategic_Alignment"],
        values="Total_Score",
        color="Risk",
        color_discrete_map={"Low":"#2ca02c","Medium":"#ff7f0e","High":"#d62728"},
    )
    sunburst_fig.update_layout(margin=dict(t=20, l=10, r=10, b=10))
    st.plotly_chart(sunburst_fig, use_container_width=True)

st.subheader("Distribution and Correlations")
col1, col2 = st.columns(2)
with col1:
    hist_fig = px.histogram(
        filtered_df,
        x="ROI_Perc",
        nbins=8,
        color="Urgency",
        barmode="group",
        color_discrete_sequence=px.colors.qualitative.Vivid,
    )
    hist_fig.update_layout(xaxis_title="ROI (%)", yaxis_title="Count")
    st.plotly_chart(hist_fig, use_container_width=True)

with col2:
    box_fig = px.box(
        filtered_df,
        x="Risk",
        y="Total_Score",
        color="Risk",
        color_discrete_map={"Low":"#2ca02c","Medium":"#ff7f0e","High":"#d62728"},
    )
    box_fig.update_layout(xaxis_title="Risk", yaxis_title="Total Score", showlegend=False)
    st.plotly_chart(box_fig, use_container_width=True)

st.markdown("---")

st.subheader("Project data table")
st.dataframe(filtered_df.sort_values("Rank").reset_index(drop=True))

st.subheader("Summary statistics")
summary = filtered_df[["Cost_M", "ROI_Perc", "Total_Score"]].describe().T
summary["range"] = summary["max"] - summary["min"]
st.dataframe(summary.style.format({"mean": ".2f", "std": ".2f", "min": ".2f", "25%": ".2f", "50%": ".2f", "75%": ".2f", "max": ".2f", "range": ".2f"}))
