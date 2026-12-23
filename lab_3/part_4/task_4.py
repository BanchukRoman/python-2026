import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px

noms = pd.read_csv('musicdataset/nominations.csv')

print("Размер:", noms.shape)
print("\033[31mПустые значения:\033[0m", noms.isna().sum())
print("\033[31mТипы:\033[0m", noms.info())
print("\033[31mОписательная статистика\033[0m",noms.describe())
print("Количество дубликатов:", noms.duplicated().sum())
noms["is_winner_num"] = noms["is_winner"].astype(int)
noms = noms.drop(columns=["work_wikipedia_title", "work_wikidata_id"])
noms["work_title"] = noms["work_title"].fillna("Unknown")
noms["credits_text"] = noms["credits_text"].fillna("Unknown")
noms["decade"] = (noms["ceremony_year"] // 10) * 10
print(noms.loc[1:500, ["performing_artists","ceremony_year","decade"]])
artists_stats = (
    noms[noms["performing_artists"] != "Unknown"]
    .groupby("performing_artists", as_index=False)
    .agg(
        nominations=("nomination_id", "count"),
        wins=("is_winner_num", "sum")
    )
)

artists_stats["win_rate"] = (artists_stats["wins"] / artists_stats["nominations"] * 100).round(1)

top_artists = artists_stats.nlargest(10, "wins")
print("\033[31mТоп-10 исполнителей:\033[0m\n", top_artists)

# pivot_field_group = pd.pivot_table(
#     noms,
#     values="nomination_id",
#     index="field_group",
#     columns="decade",
#     aggfunc="count",
#     fill_value=0
# )
pivot_category = pd.pivot_table(
    noms,
    values="nomination_id",
    index="category",
    columns="decade",
    aggfunc="count",
    fill_value=0
)
print("\033[31mСводная таблица:\033[0m\n", pivot_category)

recent_winners = noms.loc[
    (noms["is_winner"] == True) & (noms["ceremony_year"] >= 2020),
    ["ceremony_year", "category", "performing_artists"]
]
pd.set_option("display.max_columns", None)
print(f"\033[31mПобедители с 2020 года\033[0m\n: {recent_winners}")

corr_matrix = artists_stats.corr(numeric_only=True)
print("\033[31mМатрица корреляций\033[0m:\n", corr_matrix)

fig1 = px.bar(
    top_artists,
    x="performing_artists",
    y="wins",
    color="nominations",
    text_auto=True,
    title="Топ-10 исполнителей по числу номинаций на Грэмми",
    labels={"performing_artists": "Исполнитель", "nominations": "Номинации", "wins": "Победы"},
    template="plotly_white"
)
fig1.show()

by_year = noms.groupby("ceremony_year", as_index=False)["nomination_id"].count()

fig2 = px.line(
    by_year,
    x="ceremony_year",
    y="nomination_id",
    markers=True,
    title="Количество номинаций Грэмми по годам",
    labels={"ceremony_year": "Год церемонии", "nomination_id": "Число номинаций"},
    template="plotly_white"
)
fig2.show()

fig3 = px.box(
    noms,
    x="category",
    y="ceremony_year",
    color="category",
    title="Периоды существования и плотность топ-10 категорий Грэмми",
    labels={"category": "Категория", "ceremony_year": "Год церемонии"},
    template="plotly_white"
)
fig3.update_layout(showlegend=False)
fig3.show()
fig4 = px.imshow(
    pivot_category,
    text_auto=True,
    aspect="auto",
    color_continuous_scale="Blues",
    title="Активность номинаций: Группа жанров vs Десятилетие",
    labels={"x": "Десятилетие", "y": "Группа жанров", "color": "Номинаций"},
    template="plotly_white"
)
fig4.show()