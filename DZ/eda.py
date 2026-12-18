"""
Разведочный анализ датасета горных вершин.
Запускать после scraper.py: python eda.py
Результаты: папка eda_output (графики, таблицы и текстовый отчёт).
"""
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
from scraper import TYPES, validate
import matplotlib.pyplot as plt
import seaborn as sns

BASE = Path(__file__).resolve().parent
OUT = BASE / "eda_output"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(BASE / "dataset.csv", dtype=TYPES)
validate(df)
df["mountain_range"] = df["mountain_range"].astype("category")
df["country"] = df["country"].astype("category")
sns.set_theme(style="whitegrid", palette="deep")
numeric = ["elevation_m", "prominence_m", "first_ascent_year", "decade"]

# 1. Структура и качество.
with open(OUT / "eda_report.txt", "w", encoding="utf-8") as f:
    f.write("ОТЧЁТ EDA — ВАРИАНТ 9: ВЫСОЧАЙШИЕ ГОРЫ МИРА\n\n")
    f.write(f"Размер датасета: {df.shape[0]} строк × {df.shape[1]} столбцов\n\n")
    f.write("Типы данных:\n" + df.dtypes.to_string() + "\n\n")
    f.write("Пропуски:\n" + df.isna().sum().to_string() + "\n\n")
    f.write("Доля пропусков:\n" + (df.isna().mean() * 100).round(2).astype(str).add("%").to_string() + "\n\n")
    f.write(f"Полные дубликаты: {df.duplicated().sum()}\n")
    f.write(f"Дубликаты по mountain_name: {df['mountain_name'].duplicated().sum()}\n\n")
    f.write("Описательная статистика числовых признаков:\n")
    f.write(df[numeric].describe().round(2).to_string() + "\n\n")

    f.write("\nПервые пять строк\n" + df.head().to_string(index=False) + "\n")
    df.info(buf=f)
    f.write(df[["mountain_name", "mountain_range", "country"]].describe().to_string())
    f.write("\nАсимметрия\n" + df[numeric].skew().round(3).to_string() + "\n")
    f.write("Постоянные признаки: " + str(df.columns[df.nunique() <= 1].tolist()) + "\n")
    f.write("Высоты, годы, номера и десятилетия прошли логическую проверку.\n")
    f.write("Неизвестный год не заменяем средним, иначе появятся вымышленные восхождения. "
            "Такие вершины участвуют в анализе высот.\n")

# 2. Пропуски и числовые распределения.
missing = df.isna().sum().rename("missing_count").to_frame()
missing["missing_percent"] = (df.isna().mean() * 100).round(2)
missing.to_csv(OUT / "missing_values.csv", encoding="utf-8-sig")

for col in ["elevation_m", "prominence_m"]:
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.histplot(data=df, x=col, kde=True, ax=ax)
    ax.set_title(f"Распределение признака {col}")
    ax.set_xlabel("Высота, м" if col == "elevation_m" else "Проминенс, м")
    ax.set_ylabel("Количество вершин")
    fig.tight_layout()
    fig.savefig(OUT / f"hist_{col}.png", dpi=160)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(8, 4))
    sns.boxplot(data=df, x=col, ax=ax)
    ax.set_title(f"Диаграмма размаха: {col}")
    fig.tight_layout()
    fig.savefig(OUT / f"box_{col}.png", dpi=160)
    plt.close(fig)

# 3. Частоты горных систем.
range_counts = df["mountain_range"].value_counts().head(15)
range_counts.to_csv(OUT / "top_mountain_ranges.csv", header=["count"], encoding="utf-8-sig")
fig, ax = plt.subplots(figsize=(10, 7))
sns.barplot(x=range_counts.values, y=range_counts.index.tolist(), order=range_counts.index.tolist(), ax=ax)
ax.bar_label(ax.containers[0], padding=4)
ax.set_xlim(0, range_counts.max() * 1.1)
ax.set_title("15 хребтов с наибольшим числом вершин")
ax.set_xlabel("Количество вершин")
ax.set_ylabel("Хребет")
fig.tight_layout()
fig.savefig(OUT / "top_mountain_ranges.png", dpi=160)
plt.close(fig)

# 4. Первый подъём по десятилетиям.
decades = df["decade"].dropna().astype(int).value_counts().sort_index()
decades = decades.reindex(range(decades.index.min(), decades.index.max() + 1, 10), fill_value=0)
decades.to_csv(OUT / "ascents_by_decade.csv", header=["count"], encoding="utf-8-sig")
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(decades.index, decades.values, marker="o")
ax.set_xticks(decades.index)
ax.set_title("Первые восхождения по десятилетиям")
ax.set_xlabel("Десятилетие")
ax.set_ylabel("Количество вершин")
ax.tick_params(axis="x", rotation=45)
fig.tight_layout()
fig.savefig(OUT / "ascents_by_decade.png", dpi=160)
plt.close(fig)

# 5. Связи высоты и проминенса.
valid = df[["elevation_m", "prominence_m"]].dropna()
pearson = valid.corr(method="pearson").iloc[0, 1] if len(valid) > 1 else np.nan
spearman = valid.corr(method="spearman").iloc[0, 1] if len(valid) > 1 else np.nan
corr = df[["elevation_m", "prominence_m", "first_ascent_year"]].corr(method="spearman", numeric_only=True)
df[["elevation_m", "prominence_m", "first_ascent_year"]].corr().to_csv(OUT / "pearson_correlation.csv")
corr.to_csv(OUT / "spearman_correlation.csv", encoding="utf-8-sig")

fig, ax = plt.subplots(figsize=(7, 6))
sns.scatterplot(data=valid, x="elevation_m", y="prominence_m", ax=ax)
ax.set_title("Связь высоты и относительной высоты (проминенса)")
ax.set_xlabel("Высота над уровнем моря, м")
ax.set_ylabel("Проминенс, м")
fig.tight_layout()
fig.savefig(OUT / "elevation_vs_prominence.png", dpi=160)
plt.close(fig)

fig, ax = plt.subplots(figsize=(9, 6))
sns.heatmap(corr, annot=True, cmap="coolwarm", center=0, fmt=".2f", ax=ax)
ax.tick_params(axis="x", rotation=0)
ax.set_title("Корреляционная матрица (Спирмен)")
fig.tight_layout()
fig.savefig(OUT / "correlation_heatmap.png", dpi=160)
plt.close(fig)

# 6. Выбросы по IQR.
outlier_rows = []
for col in ["elevation_m", "prominence_m"]:
    s = df[col].dropna()
    q1, q3 = s.quantile([0.25, 0.75])
    iqr = q3 - q1
    low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    found = df[df[col].notna() & ((df[col] < low) | (df[col] > high))]
    for _, row in found.iterrows():
        outlier_rows.append({
            "feature": col, "mountain_name": row["mountain_name"],
            "value": row[col], "lower_bound": low, "upper_bound": high
        })
pd.DataFrame(outlier_rows).to_csv(OUT / "iqr_outliers.csv", index=False, encoding="utf-8-sig")

# 7. Группировка по двум крупным системам и остальным хребтам.
df["system"] = np.select(
    [df["mountain_range"].str.contains(key).to_numpy(dtype=bool)
     for key in ["Himalaya", "Karakoram"]],
    ["Гималаи", "Каракорум"], default="Остальные")
groups = df.groupby("system")["elevation_m"].agg(["count", "mean", "median"])
groups.round(2).to_csv(OUT / "system_heights.csv", encoding="utf-8-sig")
df.groupby("mountain_range", observed=True)["elevation_m"].agg(
    ["count", "mean", "median"]).round(2).to_csv(OUT / "range_heights.csv")
period = df["decade"].astype("string").fillna("Нет года")
pd.crosstab(df["system"], period, margins=True).to_csv(
    OUT / "system_by_decade.csv", encoding="utf-8-sig")

fig, ax = plt.subplots(figsize=(8, 5))
sns.boxplot(data=df, x="system", y="elevation_m", ax=ax)
ax.set(title="Высоты вершин по горным системам", xlabel="", ylabel="Высота, м")
fig.tight_layout()
fig.savefig(OUT / "system_heights.png", dpi=160)
plt.close(fig)

# Дополнительное сравнение двух выборок.
sample = df[df["system"] != "Остальные"].copy()
g = sns.pairplot(sample, vars=["elevation_m", "prominence_m", "first_ascent_year"],
                 hue="system", diag_kind="hist", corner=True, height=3)
g.savefig(OUT / "pairplot.png", dpi=130, bbox_inches="tight")
plt.close(g.fig)
fig, ax = plt.subplots(figsize=(8, 5))
sns.kdeplot(data=sample, x="elevation_m", hue="system", common_norm=False, cut=0, ax=ax)
ax.set(title="Распределение высот в двух системах", xlabel="Высота, м", ylabel="Плотность, 1/м")
fig.tight_layout()
fig.savefig(OUT / "kdeplot.png", dpi=160)
plt.close(fig)

# 8. Две проверяемые гипотезы.
# H1: высота и проминенс имеют положительную монотонную связь.
# H2: большинство вершин относится к системам Himalaya/Karakoram.
h1 = "поддерживается выборкой" if pd.notna(spearman) and spearman > 0 else "не поддерживается выборкой"
range_text = df["mountain_range"].str.lower()
hk_count = int(range_text.str.contains("himalaya|karakoram", regex=True).sum())
hk_share = hk_count / len(df) if len(df) else np.nan
h2 = "поддерживается выборкой" if pd.notna(hk_share) and hk_share > 0.5 else "не поддерживается выборкой"

with open(OUT / "eda_report.txt", "a", encoding="utf-8") as f:
    f.write("КОРРЕЛЯЦИЯ И ГИПОТЕЗЫ\n")
    f.write(f"Pearson elevation/prominence: {pearson:.3f}\n")
    f.write(f"Spearman elevation/prominence: {spearman:.3f}\n\n")
    f.write(f"H1: положительная связь высоты и проминенса — {h1} (Spearman={spearman:.3f}).\n")
    f.write(f"H2: более половины вершин относятся к Himalaya/Karakoram — {h2} "
            f"({hk_count}/{len(df)} = {hk_share:.1%}).\n\n")
    f.write("Обе проверки описательные. Корреляция не доказывает причинность.\n")
    f.write("Системы определены по словам Himalaya и Karakoram в названии хребта.\n")
    f.write(groups.round(2).to_string() + "\n")
    leaders = range_counts[range_counts == range_counts.max()]
    f.write(f"Лидеры среди хребтов: {', '.join(leaders.index)} (по {leaders.max()}).\n")
    f.write(f"Известно годов: {decades.sum()}. Максимум в {decades.idxmax()}-х "
            f"({decades.max()} первых восхождений).\n")
    f.write(decades.to_string() + "\n")
    f.write("Выбросы IQR сохраняем: значения проходят логические проверки, "
            "а выборка специально включает самые высокие вершины.\n")
    f.write(pd.DataFrame(outlier_rows).to_string(index=False) + "\n")

print(f"EDA завершён. Результаты находятся в: {OUT}")
print((OUT / "eda_report.txt").read_text(encoding="utf-8"))
