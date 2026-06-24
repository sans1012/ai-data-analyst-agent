# chart_renderer.py

import plotly.express as px


def create_chart(result, chart_config):

    chart_type = chart_config["chart_type"]

    if chart_type == "indicator":
        return None

    if hasattr(result, "reset_index"):

        df_plot = result.reset_index()

    else:

        return None

    if chart_type == "bar":

        fig = px.bar(
            df_plot,
            x=df_plot.columns[0],
            y=df_plot.columns[1],
            title="Analysis Result"
        )

        return fig

    return None