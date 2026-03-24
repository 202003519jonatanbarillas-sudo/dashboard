# uso de la libreria bokeh + panel
import pandas as pd
import panel as pn
from bokeh.plotting import figure, ColumnDataSource
from bokeh.io import curdoc
from bokeh.models import (
    HoverTool, BoxZoomTool, WheelZoomTool, PanTool, SaveTool,
    ResetTool, UndoTool, RedoTool, ZoomInTool, ZoomOutTool, WheelPanTool
)

pn.extension()

# Datos
df = pd.DataFrame({
    "Año": [2015, 2016, 2017, 2018, 2019, 2020],
    "PIB": [50, 55, 53, 60, 65, 62],
    "Inflación": [3, 4, 2, 5, 6, 4]
})

source = ColumnDataSource(df)

# Configuración de herramientas
hover = HoverTool(tooltips=[("Año", "@Año"), ("PIB", "@PIB"), ("Inflación", "@Inflación")])
tools = [
    hover, BoxZoomTool(), PanTool(), WheelZoomTool(),
    WheelPanTool(dimension="width"), WheelPanTool(dimension="height"),
    UndoTool(), RedoTool(), ResetTool(), SaveTool(),
    ZoomInTool(), ZoomOutTool()
]

# Función para crear gráfico con tema y filtro de año
def make_plot(theme="dark_minimal", max_year=2020):
    curdoc().theme = theme
    filtered = df[df["Año"] <= max_year]
    source = ColumnDataSource(filtered)

    p = figure(
        title="Economía",
        x_axis_label="Año",
        y_axis_label="PIB",
        width=800,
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
    p.legend.text_font = 'Times New Roman'
    p.legend.text_font_style = 'bold'

    # Gráfico
    p.circle("Año", "PIB", size=8, source=source, color="red", line_color='white', legend_label="PIB")
    p.line("Año", "PIB", line_width=2, source=source, color="blue", legend_label="PIB")

    p.legend.location = "top_left"
    return p

# Widgets
select = pn.widgets.Select(name="Tema", options=["dark_minimal", "light_minimal"], value="dark_minimal")
slider = pn.widgets.IntSlider(name="Año máximo", start=2015, end=2020, value=2020)

# Vincular widgets con gráfico
plot_pane = pn.bind(make_plot, theme=select, max_year=slider)

# Layout final
app = pn.Column(select, slider, plot_pane)
app.servable()