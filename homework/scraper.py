import argparse
import json
import os
import time
from datetime import datetime, timezone

import pandas as pd
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://www.scrapethissite.com/pages/forms/"
DEFAULT_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) PIK-IBM-Homework/1.0"
}


def fetch_page(url: str, params: dict, retries: int = 3, timeout: int = 15) -> str:
    last_err = None
    for attempt in range(1, retries + 1):
        try:
            resp = requests.get(url, params=params, headers=DEFAULT_HEADERS, timeout=timeout)
            resp.raise_for_status()
            resp.encoding = "utf-8"
            return resp.text
        except requests.RequestException as exc:
            last_err = exc
            if attempt < retries:
                time.sleep(1.0 * attempt)
    raise RuntimeError(f"Не удалось загрузить {url} ({params}): {last_err}")


def parse_int(text: str):
    cleaned = text.strip()
    return int(cleaned) if cleaned else None


def parse_float(text: str):
    cleaned = text.strip()
    return float(cleaned) if cleaned else None


def parse_teams_from_html(html: str) -> list:
    soup = BeautifulSoup(html, "html.parser")
    rows = []
    for tr in soup.select("tr.team"):
        name_tag = tr.select_one("td.name")
        year_tag = tr.select_one("td.year")
        wins_tag = tr.select_one("td.wins")
        losses_tag = tr.select_one("td.losses")
        ot_tag = tr.select_one("td.ot-losses")
        pct_tag = tr.select_one("td.pct")
        gf_tag = tr.select_one("td.gf")
        ga_tag = tr.select_one("td.ga")
        diff_tag = tr.select_one("td.diff")

        if not (name_tag and year_tag):
            continue

        wins = parse_int(wins_tag.get_text()) if wins_tag else None
        losses = parse_int(losses_tag.get_text()) if losses_tag else None
        ot_losses = parse_int(ot_tag.get_text()) if ot_tag else None
        gf = parse_int(gf_tag.get_text()) if gf_tag else None
        ga = parse_int(ga_tag.get_text()) if ga_tag else None
        goal_diff = parse_int(diff_tag.get_text()) if diff_tag else None
        win_pct = parse_float(pct_tag.get_text()) if pct_tag else None

        total_games = (wins or 0) + (losses or 0) + (ot_losses or 0)
        total_goals = (gf or 0) + (ga or 0)
        goal_diff_per_game = round(goal_diff / total_games, 3) if (goal_diff is not None and total_games > 0) else None
        year = parse_int(year_tag.get_text())
        decade = f"{(year // 10) * 10}s" if year is not None else None

        rows.append(
            {
                "team_name": name_tag.get_text(strip=True),
                "year": year,
                "decade": decade,
                "wins": wins,
                "losses": losses,
                "ot_losses": ot_losses,
                "win_pct": win_pct,
                "goals_for": gf,
                "goals_against": ga,
                "goal_diff": goal_diff,
                "total_games": total_games,
                "total_goals": total_goals,
                "goal_diff_per_game": goal_diff_per_game,
            }
        )
    return rows


def scrape_hockey_teams(max_pages: int = 24, delay: float = 0.35, retries: int = 3) -> pd.DataFrame:
    all_rows = []
    for page in range(1, max_pages + 1):
        html = fetch_page(BASE_URL, params={"page_num": page}, retries=retries)
        page_rows = parse_teams_from_html(html)
        if not page_rows:
            break
        all_rows.extend(page_rows)
        if page < max_pages:
            time.sleep(delay)
    return pd.DataFrame(all_rows)


def main():
    parser = argparse.ArgumentParser(description="Парсер статистики команд НХЛ (вариант 4)")
    parser.add_argument("--max-pages", type=int, default=24)
    parser.add_argument("--delay", type=float, default=0.35)
    parser.add_argument("--retries", type=int, default=3)
    parser.add_argument("--output", type=str, default="hockey_teams.csv")
    args = parser.parse_args()

    out_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(out_dir, args.output)
    meta_path = os.path.join(out_dir, "metadata.json")

    df = scrape_hockey_teams(max_pages=args.max_pages, delay=args.delay, retries=args.retries)
    df.to_csv(csv_path, index=False, encoding="utf-8")

    metadata = {
        "source_url": BASE_URL,
        "robots_txt": "https://www.scrapethissite.com/robots.txt",
        "collected_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
    }
    with open(meta_path, "w", encoding="utf-8") as f:
        json.dump(metadata, f, ensure_ascii=False, indent=2)

    check_df = pd.read_csv(csv_path)
    print(f"Сохранено записей: {len(check_df)}, столбцов: {check_df.shape[1]}")
    print(f"Файл: {csv_path}")
    print(f"Дата сбора: {metadata['collected_at_utc']}")


if __name__ == "__main__":
    main()
