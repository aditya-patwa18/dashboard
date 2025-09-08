import dash
from dash import dcc, html, Input, Output, State
import requests
import json

# Initialize app
app = dash.Dash(__name__, suppress_callback_exceptions=True)
server = app.server

# ---------- Function to send email ----------
def send_email(name, email):
    url = "https://api.web3forms.com/submit"
    data = {
        "access_key": "34a60dea-eb09-4d32-a2e3-171e2036f5fe",  # replace with your valid Web3Forms key
        "subject": "Dashboard Login Request",
        "from_name": name,
        "from_email": email,
        "to": "aditya123rtwo@gmail.com",
        "message": f"User {name} ({email}) is requesting access to the dashboard."
    }

    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    response = requests.post(url, data=json.dumps(data), headers=headers)
    return response.json()

# ---------- Layout ----------
app.layout = html.Div(
    [
        dcc.Location(id="url", refresh=True),
        html.Div(id="page-content"),
    ]
)

# ---------- Login Page ----------
login_layout = html.Div(
    style={"textAlign": "center", "marginTop": "100px"},
    children=[
        html.H2("🔒 Login Form (Email Confirmation Required)", style={"fontWeight": "bold"}),
        dcc.Input(id="name-input", type="text", placeholder="Enter your name", style={"margin": "10px"}),
        dcc.Input(id="email-input", type="email", placeholder="Enter your email", style={"margin": "10px"}),
        html.Button("Submit", id="submit-btn", n_clicks=0, style={"margin": "10px"}),
        html.Div(id="form-status", style={"marginTop": "20px", "fontSize": "18px"}),
    ],
)

# ---------- Dashboard Page (after login) ----------
dashboard_layout = html.Div(
    style={"textAlign": "center", "marginTop": "100px"},
    children=[
        html.H1("✅ Welcome to the Mental Health Dashboard", style={"color": "green"}),
        html.P("You have successfully confirmed your email."),
    ],
)

# ---------- Callbacks ----------
@app.callback(
    Output("form-status", "children"),
    Output("url", "pathname"),
    Input("submit-btn", "n_clicks"),
    State("name-input", "value"),
    State("email-input", "value"),
    prevent_initial_call=True,
)
def handle_login(n_clicks, name, email):
    if not name or not email:
        return html.Span("⚠️ Please fill all fields.", style={"color": "orange"}), dash.no_update

    response = send_email(name, email)

    if response.get("success"):
        return (
            html.Span("✅ Email sent successfully! Redirecting...", style={"color": "green"}),
            "/dashboard",
        )
    else:
        return (
            html.Span(f"❌ Failed: {response.get('message', 'Unknown error')}", style={"color": "red"}),
            dash.no_update,
        )

# ---------- Router ----------
@app.callback(Output("page-content", "children"), Input("url", "pathname"))
def display_page(pathname):
    if pathname == "/dashboard":
        return dashboard_layout
    return login_layout

# ---------- Run App ----------
if __name__ == "__main__":
    app.run(debug=True)
