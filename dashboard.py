import dash
from dash import dcc, html, Output, Input
import plotly.express as px
import pandas as pd
import numpy as np
import os

# ---------- Base path ----------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ---------- Load datasets ----------
df_month = pd.read_csv(os.path.join(BASE_DIR, "MonthlySessions.csv"))
df_attr = pd.read_csv(os.path.join(BASE_DIR, "StressLevelDataset.csv"))
df_students = pd.read_csv(os.path.join(BASE_DIR, "StudentScores.csv"))
df_jk_dev = pd.read_csv(os.path.join(BASE_DIR, "JK_City_Development.csv"))

# Normalize student columns
df_students.columns = [c.strip().lower() for c in df_students.columns]

# ---------- Monthly sessions bar chart ----------
fig_month = px.bar(
    df_month,
    x="Month",
    y="Sessions",
    title="Monthly Counseling Sessions",
    text="Sessions",
    height=400
)
fig_month.update_traces(marker_color="#4A90E2", textposition="outside")
fig_month.update_layout(
    margin=dict(t=50, b=40, l=40, r=40),
    plot_bgcolor="rgba(240,248,255,0.9)",
    paper_bgcolor="rgba(255,255,255,0)",
    font=dict(size=14)
)

# ---------- Stress attributes pie chart ----------
numeric_cols = df_attr.select_dtypes(include=[np.number]).columns
pie_data = df_attr[numeric_cols].sum().reset_index()
pie_data.columns = ["Attribute", "Value"]

fig_attr = px.pie(
    pie_data,
    names="Attribute",
    values="Value",
    title="Stress Attributes Distribution",
    hole=0.35,
    height=400,
    width=800,
    color_discrete_sequence=px.colors.sequential.Plasma
)
fig_attr.update_traces(
    textinfo='percent',
    textfont_size=13,
    pull=[0.02] * len(pie_data)
)
fig_attr.update_layout(
    margin=dict(t=50, b=40, l=40, r=120),
    plot_bgcolor="rgba(0,0,0,0)",
    paper_bgcolor="rgba(0,0,0,0)",
    font=dict(size=13),
    legend=dict(
        orientation="v",
        y=0.5,
        x=1.1,
        xanchor="left",
        yanchor="middle",
        font=dict(size=14)
    )
)

# ---------- J&K Development bar chart ----------
fig_dev = px.bar(
    df_jk_dev,
    x="City",
    y="development",
    title="Development Index of J&K Cities (1-10)",
    text="development",
    height=400
)
fig_dev.update_traces(marker_color="#27AE60", textposition="outside")
fig_dev.update_layout(
    margin=dict(t=50, b=40, l=40, r=40),
    plot_bgcolor="rgba(240,248,255,0.9)",
    paper_bgcolor="rgba(255,255,255,0)",
    font=dict(size=14)
)

# ---------- Initialize app ----------
app = dash.Dash(__name__)

# ---------- Layout ----------
app.layout = html.Div([
    html.H1("✨ Mental Health Dashboard ✨", style={
        "textAlign": "center",
        "color": "#2C3E50",
        "marginBottom": "20px",
        "fontFamily": "Arial Black"
    }),

    # Row 1 (bar + pie)
    html.Div([
        html.Div([dcc.Graph(figure=fig_month)], style={
            "flex": "1",
            "background": "white",
            "padding": "10px",
            "borderRadius": "12px",
            "boxShadow": "2px 2px 8px rgba(0,0,0,0.2)",
            "marginRight": "10px",
            "minHeight": "420px"
        }),
        html.Div([dcc.Graph(figure=fig_attr)], style={
            "flex": "1",
            "background": "white",
            "padding": "10px",
            "borderRadius": "12px",
            "boxShadow": "2px 2px 8px rgba(0,0,0,0.2)",
            "marginLeft": "10px",
            "minHeight": "420px"
        })
    ], style={"display": "flex", "marginBottom": "20px", "width": "100%"}),

    # Row 2 (J&K dev chart + alert)
    html.Div([
        html.Div([dcc.Graph(figure=fig_dev)], style={
            "flex": "2",
            "background": "white",
            "padding": "10px",
            "borderRadius": "12px",
            "boxShadow": "2px 2px 8px rgba(0,0,0,0.2)",
            "marginRight": "10px",
            "minHeight": "420px"
        }),
        html.Div(id="alert-card", style={
            "flex": "1",
            "background": "white",
            "padding": "10px",
            "borderRadius": "12px",
            "boxShadow": "2px 2px 8px rgba(0,0,0,0.2)",
            "marginLeft": "10px",
            "minHeight": "420px",
            "display": "flex",
            "alignItems": "center",
            "justifyContent": "center"
        })
    ], style={"display": "flex", "width": "100%"})
], style={
    "width": "100%",
    "minHeight": "100vh",
    "padding": "20px",
    "background": "linear-gradient(135deg, #c9d6ff 0%, #e2e2e2 50%, #fbc2eb 100%)",
    "fontFamily": "Segoe UI"
})

# ---------- Callback for random student alert ----------
@app.callback(
    Output("alert-card", "children"),
    Input("alert-card", "id")   # triggers once per reload
)
def update_alert(_):
    random_student = df_students.sample(1).iloc[0]
    name, score = random_student["name"], random_student["score"]

    if score < 7:
        alert_title = "⚠️ Urgent Alert"
        alert_message = f"{name} has a stress score of {score}"
        alert_color, text_color = "#ffe6e6", "#b30000"
    else:
        alert_title = "🌟 Excellent Mental Health"
        alert_message = f"{name} has a healthy stress score of {score}"
        alert_color, text_color = "#e6ffe6", "#006600"

    return html.Div([
        html.H3(alert_title, style={
            "textAlign": "center", "color": text_color,
            "marginBottom": "15px"
        }),
        html.P(alert_message, style={
            "fontSize": "16px", "fontWeight": "bold",
            "textAlign": "center", "color": text_color,
            "margin": "0"
        })
    ], style={
        "padding": "20px",
        "backgroundColor": alert_color,
        "border": f"2px solid {text_color}",
        "borderRadius": "12px",
        "boxShadow": "3px 3px 10px rgba(0,0,0,0.2)",
        "minHeight": "350px",
        "display": "flex",
        "flexDirection": "column",
        "justifyContent": "center",
        "alignItems": "center",
        "width": "80%",
        "margin": "auto"
    })

if __name__ == "__main__":
    app.run(debug=False, use_reloader=False)

