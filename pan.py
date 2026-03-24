# uso de la libreria bokeh
import pandas as pd
from bokeh.plotting import figure, ColumnDataSource
from bokeh.io import curdoc
from bokeh.layouts import column
from bokeh.models import (
    HoverTool, BoxZoomTool, WheelZoomTool, PanTool, SaveTool,
    ResetTool, UndoTool, RedoTool, ZoomInTool, ZoomOutTool,
    WheelPanTool, Select
)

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

# Gráfico principal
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
p.title_location = "above"
p.title.text_font_size = '15pt'

p.xaxis.axis_label_text_font = 'Times New Roman'
p.xaxis.axis_label_text_font_style = 'bold'
p.yaxis.axis_label_text_font = 'Times New Roman'
p.yaxis.axis_label_text_font_style = 'bold'

p.legend.text_font = 'Times New Roman'
p.legend.text_font_style = 'bold'

# Puntos y línea
p.circle("Año", "PIB", size=8, source=source, color="red", line_color='white',
         line_alpha=0.5, legend_label="PIB")
p.line("Año", "PIB", line_width=2, source=source, color="blue",
       legend_label="PIB", line_cap='round', line_dash='solid')

p.legend.location = "top_left"

# Selector de tema
select = Select(title="Tema", value="dark_minimal", options=["dark_minimal", "light_minimal"])

def update_theme(attr, old, new):
    curdoc().theme = new

select.on_change("value", update_theme)

# Layout con gráfico y selector
curdoc().add_root(column(select, p))
curdoc().title = "Dashboard Economía"
