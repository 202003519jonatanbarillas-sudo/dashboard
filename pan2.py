# uso de la libreria bokeh + panel
import pandas as pd
import yfinance as yf
import panel as pn
from bokeh.plotting import figure, ColumnDataSource
from bokeh.io import curdoc
from bokeh.models import (
    HoverTool, BoxZoomTool, WheelZoomTool, PanTool, SaveTool,
    ResetTool, UndoTool, RedoTool, ZoomInTool, ZoomOutTool, WheelPanTool
)

pn.extension()

# Descargar datos de Brent Crude Oil (5 años, velas diarias)
df = yf.download("BZ=F", period="5y", interval="1d")
df = df.reset_index()
df["Year"] = df["Date"].dt.year

# Fuente inicial
source = ColumnDataSource(df)

# Configuración de herramientas
hover = HoverTool(tooltips=[("Fecha", "@Date{%F}"), ("Close", "@Close")],
                  formatters={"@Date": "datetime"})
tools = [
    hover, BoxZoomTool(), PanTool(), WheelZoomTool(),
    WheelPanTool(dimension="width"), WheelPanTool(dimension="height"),
    UndoTool(), RedoTool(), ResetTool(), SaveTool(),
    ZoomInTool(), ZoomOutTool()
]

# Función para crear gráfico con tema y filtro de año
def make_plot(theme="dark_minimal", max_year=df["Year"].max()):
    curdoc().theme = theme
    filtered = df[df["Year"] <= max_year]
    source = ColumnDataSource(filtered)

    p = figure(
        title="Brent Crude Oil (BZ=F)",
        x_axis_type="datetime",
        x_axis_label="Fecha",
        y_axis_label="Precio (USD)",
        width=900,
        height=400,
        toolbar_location='right',
        tools=tools
    )

    p.toolbar.autohide = True
    p.toolbar.logo = None

    # Estilos
    p.title.text_font = 'Times New Roman'
    p.title.text_font_style = 'bold'
    p.title.align = 'center'
    p.title.text_font_size = '15pt'

    p.xaxis.axis_label_text_font = 'Times New Roman'
    p.xaxis.axis_label_text_font_style = 'bold'
    p.yaxis.axis_label_text_font = 'Times New Roman'
    p.yaxis.axis_label_text_font_style = 'bold'

    # Gráfico: línea de cierre
    p.line("Date", "Close", line_width=2, source=source, color="blue", legend_label="Precio")
    p.circle("Date", "Close", size=4, source=source, color="red", legend_label="Precio")

    p.legend.location = "top_left"
    return p

# Widgets
select = pn.widgets.Select(name="Tema", options=["dark_minimal", "light_minimal"], value="dark_minimal")
slider = pn.widgets.IntSlider(name="Año máximo", start=df["Year"].min(), end=df["Year"].max(), value=df["Year"].max())

# Vincular widgets con gráfico
plot_pane = pn.bind(make_plot, theme=select, max_year=slider)

# Layout final
app = pn.Column(select, slider, plot_pane)
app.servable()