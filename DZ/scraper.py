"""Вариант 9. Сбор пронумерованных вершин из таблицы Википедии."""
import argparse
import json
import re
import time
from datetime import datetime
from pathlib import Path
from urllib.robotparser import RobotFileParser

import pandas as pd
import requests
from bs4 import BeautifulSoup

BASE = Path(__file__).resolve().parent
URL = "https://en.wikipedia.org/wiki/List_of_highest_mountains_on_Earth"
ROBOTS_URL = "https://en.wikipedia.org/robots.txt"
AGENT = f"EducationalMountainScraper/1.1 (student project; {URL})"
TYPES = {
    "rank": "Int64", "mountain_name": "string", "elevation_m": "float64",
    "prominence_m": "float64", "mountain_range": "string", "country": "string",
    "first_ascent_year": "Int64", "decade": "Int64",
}


def fetch(session, url, delay=1):
    """Повторяем только временные ошибки, максимум три попытки."""
    for attempt in range(3):
        try:
            response = session.get(url, timeout=30)
            response.raise_for_status()
            response.encoding = "utf-8"
            return response.text
        except (requests.Timeout, requests.ConnectionError, requests.HTTPError) as error:
            if attempt == 2:
                raise
            wait = max(delay, 2 ** attempt)
            if error.response is not None:
                if error.response.status_code not in (429, 500, 502, 503, 504):
                    raise
                retry = error.response.headers.get("Retry-After", "0")
                if not retry.isdigit():
                    raise
                wait = max(wait, int(retry))
            time.sleep(wait)


def check_robots(session):
    rules = RobotFileParser(ROBOTS_URL)
    lines = fetch(session, ROBOTS_URL).splitlines()
    rules.parse(lines)
    if not rules.can_fetch(AGENT, URL):
        raise PermissionError("robots.txt запрещает сбор с этой страницы")
    rate = rules.request_rate(AGENT)
    interval = rate.seconds / rate.requests if rate and rate.requests else 0
    return max(1.0, rules.crawl_delay(AGENT) or 0, interval)


def clean_text(cell):
    text = re.sub(r"\[[^]]*\]", "", cell.get_text(" ", strip=True))
    return " ".join(text.split()).replace("( ", "(").replace(" )", ")")


def meters(cell):
    # Берём значение перед метрами, игнорируя футы в скобках.
    match = re.search(r"([\d, ]+(?:\.\d+)?)\s*m(?:etres|eters)?\b", clean_text(cell))
    if not match:
        raise ValueError(f"Не найдены метры: {clean_text(cell)}")
    return float(re.sub(r"[, ]", "", match[1]))


def parse_table(html):
    soup = BeautifulSoup(html, "lxml")
    fields = ["rank", "mountain name", "height", "prominence", "range", "first ascent", "country"]
    for table in soup.select("table.wikitable"):
        headers = [clean_text(c).lower() for c in table.find("tr").select("th")]
        positions = {key: i for i, title in enumerate(headers)
                     for key in fields if title.startswith(key)}
        if len(positions) == len(fields):
            break
    else:
        raise ValueError("Не найдена таблица с нужными заголовками")

    rows = []
    for tr in table.select("tr")[1:]:
        cells = tr.find_all(["td", "th"], recursive=False)
        if len(cells) != len(headers):
            raise ValueError("Структура строки изменилась, проверьте объединённые ячейки")
        data = {key: cells[i] for key, i in positions.items()}
        rank = clean_text(data["rank"])
        if rank == "S":  # Побочные вершины без собственного места в рейтинге.
            continue
        name = data["mountain name"]
        year = re.search(r"\b(?:1[5-9]|20)\d{2}\b", clean_text(data["first ascent"]))
        # В этой таблице все названия стран однословные.
        countries = clean_text(data["country"]).replace(",", " ").split()
        rows.append({
            "rank": int(rank),
            "mountain_name": clean_text(name.find("li") or name),
            "elevation_m": meters(data["height"]),
            "prominence_m": meters(data["prominence"]),
            "mountain_range": clean_text(data["range"]),
            "country": ", ".join(sorted(set(countries))),
            "first_ascent_year": int(year[0]) if year else None,
        })
    return rows


def validate(df):
    if len(df) < 100 or sorted(df["rank"].dropna()) != list(range(1, len(df) + 1)):
        raise ValueError("Меньше 100 вершин или нарушена нумерация")
    for col in ["mountain_name", "mountain_range", "country"]:
        if df[col].fillna("").str.strip().eq("").any():
            raise ValueError(f"Пустое поле {col}")
    if df["mountain_name"].duplicated().any():
        raise ValueError("Проверьте совпадающие названия вершин")
    if not df["prominence_m"].between(0, df["elevation_m"], inclusive="right").all():
        raise ValueError("Неверная высота или проминенс")
    years = df["first_ascent_year"]
    if not years.dropna().between(1500, datetime.now().year).all():
        raise ValueError("Неверный год")
    if not df["decade"].equals(years // 10 * 10):
        raise ValueError("Неверное десятилетие")


def save_data(rows, output, collected_at, delay):
    df = pd.DataFrame(rows)
    df["decade"] = df["first_ascent_year"].astype("Int64") // 10 * 10
    df = df.astype(TYPES)
    validate(df)
    output.mkdir(parents=True, exist_ok=True)
    temp = output / "dataset.csv.tmp"
    df.to_csv(temp, index=False, encoding="utf-8-sig")
    check = pd.read_csv(temp, dtype=TYPES)
    pd.testing.assert_frame_equal(df, check, check_exact=True)
    temp.replace(output / "dataset.csv")
    metadata = dict(source_url=URL, robots_url=ROBOTS_URL, collected_at=collected_at,
                    records=len(df), columns=list(df.columns), delay_seconds=delay,
                    selection="Только числовые места рейтинга, без строк S")
    (output / "metadata.json").write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
    print(df.shape, df.head(), sep="\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=BASE, help="Папка для CSV и метаданных")
    args = parser.parse_args()
    with requests.Session() as session:
        session.headers.update({"User-Agent": AGENT})
        delay = check_robots(session)
        time.sleep(delay)
        html = fetch(session, URL, delay)
    collected_at = datetime.now().astimezone().isoformat(timespec="seconds")
    save_data(parse_table(html), args.output, collected_at, delay)


if __name__ == "__main__":
    main()
