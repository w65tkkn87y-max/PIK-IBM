import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "hockey_teams.csv")
CHARTS_DIR = os.path.join(BASE_DIR, "charts")
os.makedirs(CHARTS_DIR, exist_ok=True)

sns.set_theme(style="whitegrid", palette="deep")
plt.rcParams["figure.dpi"] = 180


def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["decade"] = df["decade"].astype("category")
    return df


def print_overview(df: pd.DataFrame):
    print("=== 1. ПЕРВИЧНЫЙ ОСМОТР ===")
    print("shape:", df.shape)
    print("\ndtypes:\n", df.dtypes)
    print("\nhead(5):\n", df.head())
    print("\nПропуски (кол-во):\n", df.isna().sum())
    print("\nПропуски (доля):\n", df.isna().mean().round(4))
    print("\nПолные дубликаты:", df.duplicated().sum())
    print("Дубликаты (team_name + year):", df.duplicated(subset=["team_name", "year"]).sum())

    print("\n=== 2. ОПИСАТЕЛЬНАЯ СТАТИСТИКА ===")
    print(df.describe().round(3))
    print("\nКатегориальные:\n", df.describe(include=["str", "category"]))
    print("\nАсимметрия (skew):\n", df.skew(numeric_only=True).round(3))


def analyze_outliers_iqr(df: pd.DataFrame, col: str) -> pd.DataFrame:
    q1 = df[col].quantile(0.25)
    q3 = df[col].quantile(0.75)
    iqr = q3 - q1
    low = q1 - 1.5 * iqr
    high = q3 + 1.5 * iqr
    outliers = df[(df[col] < low) | (df[col] > high)].sort_values(col)
    print(f"\n=== 3. ВЫБРОСЫ IQR ПО {col} (границы [{low:.2f}, {high:.2f}]) ===")
    print(f"Найдено выбросов: {len(outliers)}")
    if not outliers.empty:
        print(outliers[["team_name", "year", "wins", "losses", "goal_diff", "win_pct"]].to_string(index=False))
    return outliers


def answer_variant_questions(df: pd.DataFrame):
    print("\n=== 4. ВОПРОСЫ ВАРИАНТА 4 ===")
    yearly = df.groupby("year").agg(
        teams=("team_name", "count"),
        mean_win_pct=("win_pct", "mean"),
        mean_gf=("goals_for", "mean"),
        mean_ga=("goals_against", "mean"),
    ).round(3)
    print("Динамика по годам (первые 5 и последние 5):\n", pd.concat([yearly.head(5), yearly.tail(5)]))

    pearson = df["goal_diff"].corr(df["win_pct"], method="pearson")
    spearman = df["goal_diff"].corr(df["win_pct"], method="spearman")
    print(f"\nКорреляция goal_diff vs win_pct: Pearson = {pearson:.4f}, Spearman = {spearman:.4f}")

    best_teams = (
        df.groupby("team_name")
        .agg(
            seasons=("year", "count"),
            mean_win_pct=("win_pct", "mean"),
            total_wins=("wins", "sum"),
            total_goal_diff=("goal_diff", "sum"),
        )
        .query("seasons >= 10")
        .sort_values("mean_win_pct", ascending=False)
        .head(10)
        .round(3)
    )
    print("\nТоп-10 лучших команд (>= 10 сезонов) по среднему проценту побед:\n", best_teams)


def check_hypotheses(df: pd.DataFrame):
    print("\n=== 5. ПРОВЕРКА ГИПОТЕЗ ===")
    h1_corr = df["goals_for"].corr(df["win_pct"], method="spearman")
    h1_ga_corr = df["goals_against"].corr(df["win_pct"], method="spearman")
    print(
        f"Гипотеза 1 (Забитые голы влияют на win_pct сильнее, чем пропущенные?): "
        f"Spearman(goals_for, win_pct) = {h1_corr:.4f}, Spearman(goals_against, win_pct) = {h1_ga_corr:.4f}"
    )

    h2 = df.groupby("decade", observed=True)["total_goals"].agg(["count", "mean", "median"]).round(2)
    print("\nГипотеза 2 (Средняя результативность снизилась в 2000-х и 2010-х по сравнению с 1990-ми):")
    print(h2)


def build_charts(df: pd.DataFrame):
    # 1. Распределение goal_diff: гистограмма + KDE + boxplot
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.8))
    sns.histplot(df["goal_diff"], kde=True, bins=25, ax=axes[0], color="#2563EB")
    axes[0].set_title("Распределение разницы голов (goal_diff) + KDE")
    axes[0].set_xlabel("Разница голов за сезон")
    axes[0].set_ylabel("Количество команд-сезонов")

    sns.boxplot(x=df["goal_diff"], ax=axes[1], color="#60A5FA")
    axes[1].set_title("Boxplot разницы голов (поиск выбросов IQR)")
    axes[1].set_xlabel("Разница голов за сезон")
    plt.tight_layout()
    plt.savefig(os.path.join(CHARTS_DIR, "1_goal_diff_dist.png"))
    plt.close()

    # 2. Динамика среднего процента побед и голов по годам
    yearly = df.groupby("year").agg(mean_win_pct=("win_pct", "mean"), mean_gf=("goals_for", "mean")).reset_index()
    fig, ax1 = plt.subplots(figsize=(11, 4.8))
    ax1.plot(yearly["year"], yearly["mean_gf"], marker="o", color="#1D4ED8", label="Средние забитые голы (goals_for)")
    ax1.set_xlabel("Год сезона")
    ax1.set_ylabel("Среднее число голов за сезон", color="#1D4ED8")
    ax1.tick_params(axis="y", labelcolor="#1D4ED8")

    ax2 = ax1.twinx()
    ax2.plot(yearly["year"], yearly["mean_win_pct"], marker="s", linestyle="--", color="#D97706", label="Средний win_pct")
    ax2.set_ylabel("Средний процент побед (win_pct)", color="#D97706")
    ax2.tick_params(axis="y", labelcolor="#D97706")

    plt.title("Динамика забитых голов и процента побед по годам (1990–2011)")
    fig.tight_layout()
    plt.savefig(os.path.join(CHARTS_DIR, "2_yearly_trends.png"))
    plt.close()

    # 3. Связь goal_diff и win_pct + тепловая карта корреляций
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.2))
    sns.scatterplot(data=df, x="goal_diff", y="win_pct", hue="decade", alpha=0.75, ax=axes[0])
    axes[0].set_title("Связь разницы голов и процента побед")
    axes[0].set_xlabel("Разница голов (goal_diff)")
    axes[0].set_ylabel("Процент побед (win_pct)")

    num_cols = ["wins", "losses", "win_pct", "goals_for", "goals_against", "goal_diff", "total_games"]
    corr = df[num_cols].corr(method="spearman")
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", center=0, ax=axes[1])
    axes[1].set_title("Матрица корреляций Спирмена")
    plt.tight_layout()
    plt.savefig(os.path.join(CHARTS_DIR, "3_scatter_and_corr.png"))
    plt.close()

    # 4. Топ-10 команд по среднему win_pct и распределение по десятилетиям (KDE + boxplot)
    top10 = (
        df.groupby("team_name")
        .agg(seasons=("year", "count"), mean_win_pct=("win_pct", "mean"))
        .query("seasons >= 10")
        .sort_values("mean_win_pct", ascending=False)
        .head(10)
        .reset_index()
    )
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.0))
    sns.barplot(data=top10, y="team_name", x="mean_win_pct", hue="team_name", legend=False, palette="Blues_r", ax=axes[0])
    axes[0].set_title("Топ-10 команд (≥10 сезонов) по среднему win_pct")
    axes[0].set_xlabel("Средний процент побед")
    axes[0].set_ylabel("")
    axes[0].set_xlim(0.45, 0.65)

    sns.kdeplot(data=df, x="goals_for", hue="decade", fill=True, common_norm=False, alpha=0.35, ax=axes[1])
    axes[1].set_title("KDE-распределение забитых голов по десятилетиям")
    axes[1].set_xlabel("Забитые голы за сезон (goals_for)")
    axes[1].set_ylabel("Плотность")
    plt.tight_layout()
    plt.savefig(os.path.join(CHARTS_DIR, "4_top10_and_kde.png"))
    plt.close()

    # 5. Pairplot (дополнительное задание +10 баллов)
    pair_cols = ["wins", "win_pct", "goals_for", "goals_against", "goal_diff", "decade"]
    g = sns.pairplot(df[pair_cols], hue="decade", corner=True, plot_kws={"alpha": 0.55, "s": 24})
    g.fig.suptitle("Pairplot основных числовых признаков НХЛ по десятилетиям", y=1.01)
    g.savefig(os.path.join(CHARTS_DIR, "5_pairplot.png"), dpi=160, bbox_inches="tight")
    plt.close()
    print("\nГрафики сохранены в:", CHARTS_DIR)


def main():
    df = load_data(CSV_PATH)
    print_overview(df)
    analyze_outliers_iqr(df, "goal_diff")
    answer_variant_questions(df)
    check_hypotheses(df)
    build_charts(df)


if __name__ == "__main__":
    main()
