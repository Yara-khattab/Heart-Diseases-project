import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from plotly.subplots import make_subplots
import webbrowser
import plotly.graph_objects as go
import plotly.io as pio
import pygwalker as pyg
pio.renderers.default = "browser"
df = px.data.gapminder()
html = pyg.to_html(df)
with open("gwalker.html", "w", encoding="utf-8") as f:
    f.write(html)
import webbrowser
webbrowser.open("gwalker.html")

