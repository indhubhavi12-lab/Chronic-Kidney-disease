import plotly.express as px
import pandas as pd

def create_chart(data):
    df = pd.DataFrame([data], columns=['glucose','urea','creatinine','pcv','wbc'])
    fig = px.bar(df.T, title="Patient Health Values")
    return fig.to_html(full_html=False)