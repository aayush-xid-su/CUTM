# 1. IMPORT REQUIRED LIBRARIES
import pandas as pd
import numpy as np

from pathlib import Path

from dash import Dash, html, dcc, Input, Output

import plotly.express as px

# 2. LOAD AND PREPARE DATASET
# Get project directory automatically
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset path
DATASET_PATH = BASE_DIR / "Dataset" / "Wednesday_Cleaned.csv.gz"

# Load cleaned dataset
df = pd.read_csv(DATASET_PATH,compression="gzip",parse_dates=["Timestamp"])

# Remove unnecessary spaces from column names
df.columns = df.columns.str.strip()

# Create traffic classification column
df["Traffic Type"] = np.where(df["Label"] == "BENIGN","BENIGN","ATTACK")

print("\nCYBERATTACK DATASET LOADED SUCCESSFULLY")
print("---------------------------------------")
print("Dataset Shape:", df.shape)
print("Total Records:", len(df))
print("Total Features:", len(df.columns))

print("\nTraffic Type Distribution:")
print(df["Traffic Type"].value_counts())

print("\nAttack Category Distribution:")
print(df["Label"].value_counts())

print("\nTimestamp Range:")
print("Start:", df["Timestamp"].min())
print("End:", df["Timestamp"].max())

print("\nMissing Values:", df.isnull().sum().sum())
print("Duplicate Records:", df.duplicated().sum())


# 3. CALCULATE DASHBOARD KPI VALUES

total_records = len(df)

benign_records = (df["Traffic Type"] == "BENIGN").sum()

attack_records = (df["Traffic Type"] == "ATTACK").sum()

benign_percentage = (
    benign_records / total_records
) * 100

attack_percentage = (
    attack_records / total_records
) * 100

print("\nDASHBOARD KPI VALUES")
print("--------------------")
print(f"Total Records: {total_records:,}")
print(f"BENIGN Records: {benign_records:,}")
print(f"ATTACK Records: {attack_records:,}")
print(f"BENIGN Percentage: {benign_percentage:.2f}%")
print(f"ATTACK Percentage: {attack_percentage:.2f}%")


# 4. CREATE KPI CARDS
def create_kpi_card(title, value, description, card_class):

    return html.Div(
        [
            html.H4(title),
            html.H2(value),
            html.P(description)
        ],
        className=f"kpi-card {card_class}"
    )


kpi_cards = [

    create_kpi_card(
        "Total Records",
        f"{total_records:,}",
        "Total network flows",
        "total-card"
    ),

    create_kpi_card(
        "BENIGN Traffic",
        f"{benign_records:,}",
        f"{benign_percentage:.2f}% of total traffic",
        "benign-card"
    ),

    create_kpi_card(
        "ATTACK Traffic",
        f"{attack_records:,}",
        f"{attack_percentage:.2f}% of total traffic",
        "attack-card"
    ),

    create_kpi_card(
        "Attack Percentage",
        f"{attack_percentage:.2f}%",
        "Percentage of malicious traffic",
        "percentage-card"
    )

]


# 5. TRAFFIC DISTRIBUTION DATA
traffic_counts = (
    df["Traffic Type"]
    .value_counts()
    .reindex(["BENIGN", "ATTACK"], fill_value=0)
    .rename_axis("Traffic Type")
    .reset_index(name="Record Count")
)


# 6. TRAFFIC DISTRIBUTION PIE CHART
traffic_pie = px.pie(
    traffic_counts,
    names="Traffic Type",
    values="Record Count",
    title="BENIGN vs ATTACK Traffic Distribution",
    hole=0.45,
    color="Traffic Type",
    color_discrete_map={
        "BENIGN": "#198754",
        "ATTACK": "#dc3545"
    }
)

traffic_pie.update_traces(
    textinfo="label+percent",
    hovertemplate=(
        "<b>%{label}</b><br>"
        "Records: %{value:,}<br>"
        "Percentage: %{percent}"
        "<extra></extra>"
    )
)

traffic_pie.update_layout(
    template="plotly_white",
    title_x=0.5
)


# 7. BENIGN VS ATTACK COMPARISON CHART
benign_attack_chart = px.bar(
    traffic_counts,
    x="Traffic Type",
    y="Record Count",
    color="Traffic Type",
    title="Comparison of BENIGN and ATTACK Records",
    text="Record Count",
    color_discrete_map={
        "BENIGN": "#198754",
        "ATTACK": "#dc3545"
    }
)

benign_attack_chart.update_traces(
    texttemplate="%{text:,}",
    textposition="outside"
)

benign_attack_chart.update_layout(
    template="plotly_white",
    title_x=0.5,
    xaxis_title="Traffic Type",
    yaxis_title="Number of Records",
    showlegend=False
)


# 8. ATTACK CATEGORY ANALYSIS

attack_data = df[df["Label"] != "BENIGN"]

attack_counts = (
    attack_data["Label"]
    .value_counts()
    .rename_axis("Attack Category")
    .reset_index(name="Record Count")
)

# Calculate percentage of total attack records
total_attack_records = attack_counts["Record Count"].sum()

attack_counts["Percentage"] = (
    attack_counts["Record Count"] /
    total_attack_records
) * 100


# Attack category count chart
attack_chart = px.bar(
    attack_counts,
    x="Attack Category",
    y="Record Count",
    color="Attack Category",
    title="Attack Category Distribution",
    text="Record Count"
)

attack_chart.update_traces(
    texttemplate="%{text:,}",
    textposition="outside"
)

attack_chart.update_layout(
    template="plotly_white",
    title_x=0.5,
    xaxis_title="Attack Category",
    yaxis_title="Number of Records",
    showlegend=False,
    xaxis_tickangle=-25
)


# Attack category percentage chart
attack_percentage_chart = px.bar(
    attack_counts,
    x="Attack Category",
    y="Percentage",
    color="Attack Category",
    title="Percentage Distribution of Attack Categories",
    text="Percentage"
)

attack_percentage_chart.update_traces(
    texttemplate="%{text:.2f}%",
    textposition="outside"
)

attack_percentage_chart.update_layout(
    template="plotly_white",
    title_x=0.5,
    xaxis_title="Attack Category",
    yaxis_title="Percentage of Attack Traffic (%)",
    showlegend=False,
    xaxis_tickangle=-25
)


# 9. TIME-BASED TRAFFIC ANALYSIS
# Group records into 5-minute intervals
time_data = (
    df.groupby(
        [
            pd.Grouper(
                key="Timestamp",
                freq="5min"
            ),
            "Traffic Type"
        ]
    )
    .size()
    .reset_index(name="Record Count")
)

time_chart = px.line(
    time_data,
    x="Timestamp",
    y="Record Count",
    color="Traffic Type",
    title="Network Traffic Over Time",
    markers=True,
    color_discrete_map={
        "BENIGN": "#198754",
        "ATTACK": "#dc3545"
    }
)

time_chart.update_layout(
    template="plotly_white",
    title_x=0.5,
    xaxis_title="Timestamp",
    yaxis_title="Number of Network Flows",
    hovermode="x unified",
    legend_title="Traffic Type"
)

time_chart.update_traces(
    line=dict(width=2),
    marker=dict(size=4)
)


# 10. NETWORK FEATURE ANALYSIS
feature_columns = [
    "Flow Duration",
    "Total Fwd Packets",
    "Total Backward Packets",
    "Packet Length Mean",
    "Average Packet Size"
]

# Calculate median values for each traffic type
feature_data = (
    df.groupby("Traffic Type")[feature_columns]
    .median()
    .reset_index()
)

# Convert data into long format
feature_data_long = feature_data.melt(
    id_vars="Traffic Type",
    var_name="Network Feature",
    value_name="Median Value"
)

# Create separate panels for each feature
feature_chart = px.bar(
    feature_data_long,
    x="Traffic Type",
    y="Median Value",
    color="Traffic Type",
    facet_col="Network Feature",
    facet_col_wrap=2,
    title="Network Feature Comparison: BENIGN vs ATTACK",
    color_discrete_map={
        "BENIGN": "#198754",
        "ATTACK": "#dc3545"
    }
)

# Give each feature an independent Y-axis
feature_chart.update_yaxes(matches=None)

feature_chart.update_layout(
    template="plotly_white",
    title_x=0.5,
    showlegend=False,
    height=850
)

feature_chart.update_xaxes(
    title_text="Traffic Type"
)

feature_chart.update_yaxes(
    title_text="Median Value"
)



# 11. INITIALIZE DASH APPLICATION
app = Dash(__name__)

app.title = "Cyberattack Analysis Dashboard"


# 12. DASHBOARD LAYOUT

app.layout = html.Div(

    [

        # Dashboard Header
        html.Div(
            [

                html.H1(
                    "Cyberattack Data Analysis Dashboard"
                ),

                html.P(
                    "Interactive Analysis and Visualization "
                    "of CIC-IDS2017 Network Traffic"
                )

            ],
            className="dashboard-header"
        ),


        # KPI Section
        html.H2("Network Traffic Overview"),

        html.Div(
            kpi_cards,
            id="kpi-container",
            className="kpi-container"
        ),


        # Traffic Distribution
        html.H2("Traffic Distribution"),

        html.Div(
            [

                dcc.Graph(
                    id="traffic-distribution",
                    figure=traffic_pie
                ),

                dcc.Graph(
                    id="benign-attack-comparison",
                    figure=benign_attack_chart
                )

            ],
            className="chart-container"
        ),


        # Traffic Filters
        html.H2("Traffic Filters"),

        html.Div(
            [

                html.Label("Select Traffic Type:"),

                dcc.Dropdown(
                    id="traffic-filter",
                    options=[
                        {
                            "label": "All Traffic",
                            "value": "ALL"
                        },
                        {
                            "label": "BENIGN",
                            "value": "BENIGN"
                        },
                        {
                            "label": "ATTACK",
                            "value": "ATTACK"
                        }
                    ],
                    value="ALL",
                    clearable=False
                )

            ],
            style={
                "maxWidth": "400px",
                "marginBottom": "25px"
            }
        ),


        # Attack Category Analysis
        html.H2("Attack Category Analysis"),

        dcc.Graph(
            id="attack-category-chart",
            figure=attack_chart
        ),

        dcc.Graph(
            id="attack-category-percentage-chart",
            figure=attack_percentage_chart
        ),


        # Time-Based Analysis
        html.H2("Time-Based Traffic Analysis"),

        dcc.Graph(
            id="time-analysis-chart",
            figure=time_chart
        ),


        # Network Feature Analysis
        html.H2("Network Feature Analysis"),

        dcc.Graph(
            id="feature-analysis-chart",
            figure=feature_chart
        ),


        # Footer
        html.Div(
            [

                html.P(
                    "Academic Project: Cyberattack Data Analysis "
                    "and Visualization Using Python"
                ),

                html.P(
                    "Dataset: CIC-IDS2017 - Wednesday Working Hours"
                )

            ],
            className="dashboard-footer"
        )

    ],
    className="main-container"
)


# 13. INTERACTIVE DASHBOARD CALLBACK

@app.callback(

    Output("attack-category-chart", "figure"),

    Output("time-analysis-chart", "figure"),

    Output("attack-category-percentage-chart", "figure"),

    Output("feature-analysis-chart", "figure"),

    Input("traffic-filter", "value")

)

def update_dashboard(selected_traffic):

    # FILTER DATASET
    if selected_traffic == "BENIGN":

        filtered_df = df[
            df["Traffic Type"] == "BENIGN"
        ]

    elif selected_traffic == "ATTACK":

        filtered_df = df[
            df["Traffic Type"] == "ATTACK"
        ]

    else:

        filtered_df = df

    # UPDATE ATTACK CATEGORY DATA
    filtered_attack_data = filtered_df[
        filtered_df["Label"] != "BENIGN"
    ]

    category_data = (
        filtered_attack_data["Label"]
        .value_counts()
        .rename_axis("Attack Category")
        .reset_index(name="Record Count")
    )

    total_selected_attacks = category_data["Record Count"].sum()

    if total_selected_attacks > 0:

        category_data["Percentage"] = (
            category_data["Record Count"] /
            total_selected_attacks
        ) * 100

    else:

        category_data["Percentage"] = 0

    # UPDATE ATTACK CATEGORY COUNT CHART
    category_figure = px.bar(
        category_data,
        x="Attack Category",
        y="Record Count",
        color="Attack Category",
        title="Attack Category Distribution",
        text="Record Count"
    )

    category_figure.update_traces(
        texttemplate="%{text:,}",
        textposition="outside"
    )

    category_figure.update_layout(
        template="plotly_white",
        title_x=0.5,
        xaxis_title="Attack Category",
        yaxis_title="Number of Records",
        showlegend=False,
        xaxis_tickangle=-25
    )


    # UPDATE ATTACK CATEGORY PERCENTAGE CHART
    percentage_figure = px.bar(
        category_data,
        x="Attack Category",
        y="Percentage",
        color="Attack Category",
        title="Percentage Distribution of Attack Categories",
        text="Percentage"
    )

    percentage_figure.update_traces(
        texttemplate="%{text:.2f}%",
        textposition="outside"
    )

    percentage_figure.update_layout(
        template="plotly_white",
        title_x=0.5,
        xaxis_title="Attack Category",
        yaxis_title="Percentage of Attack Traffic (%)",
        showlegend=False,
        xaxis_tickangle=-25
    )


    # HANDLE BENIGN-ONLY SELECTION
    if selected_traffic == "BENIGN":

        for figure in [
            category_figure,
            percentage_figure
        ]:

            figure.add_annotation(
                text="No attack records in BENIGN traffic.",
                x=0.5,
                y=0.5,
                xref="paper",
                yref="paper",
                showarrow=False,
                font=dict(size=16)
            )

            figure.update_xaxes(visible=False)
            figure.update_yaxes(visible=False)


    # UPDATE TIME-BASED TRAFFIC CHART
    filtered_time_data = (
        filtered_df.groupby(
            [
                pd.Grouper(
                    key="Timestamp",
                    freq="5min"
                ),
                "Traffic Type"
            ]
        )
        .size()
        .reset_index(name="Record Count")
    )

    time_figure = px.line(
        filtered_time_data,
        x="Timestamp",
        y="Record Count",
        color="Traffic Type",
        title=f"Network Traffic Over Time - {selected_traffic}",
        markers=True,
        color_discrete_map={
            "BENIGN": "#198754",
            "ATTACK": "#dc3545"
        }
    )

    time_figure.update_layout(
        template="plotly_white",
        title_x=0.5,
        xaxis_title="Timestamp",
        yaxis_title="Number of Network Flows",
        hovermode="x unified",
        legend_title="Traffic Type"
    )

    time_figure.update_traces(
        line=dict(width=2),
        marker=dict(size=4)
    )


    # UPDATE NETWORK FEATURE ANALYSIS
    filtered_feature_data = (
        filtered_df.groupby("Traffic Type")[feature_columns]
        .median()
        .reset_index()
    )

    filtered_feature_long = filtered_feature_data.melt(
        id_vars="Traffic Type",
        var_name="Network Feature",
        value_name="Median Value"
    )

    updated_feature_figure = px.bar(
        filtered_feature_long,
        x="Traffic Type",
        y="Median Value",
        color="Traffic Type",
        facet_col="Network Feature",
        facet_col_wrap=2,
        title=f"Network Feature Analysis - {selected_traffic}",
        color_discrete_map={
            "BENIGN": "#198754",
            "ATTACK": "#dc3545"
        }
    )

    # Independent Y-axis for each feature
    updated_feature_figure.update_yaxes(matches=None)

    updated_feature_figure.update_layout(
        template="plotly_white",
        title_x=0.5,
        showlegend=False,
        height=850
    )

    updated_feature_figure.update_xaxes(
        title_text="Traffic Type"
    )

    updated_feature_figure.update_yaxes(
        title_text="Median Value"
    )


    # RETURN UPDATED CHARTS

    return (

        category_figure,

        time_figure,

        percentage_figure,

        updated_feature_figure

    )


# 14. RUN DASH APPLICATION

if __name__ == "__main__":

    app.run(debug=True)
