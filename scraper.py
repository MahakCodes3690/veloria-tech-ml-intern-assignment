import re
import time

import pandas as pd
import requests
from bs4 import BeautifulSoup


HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/125.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
}

BASE_URL = "https://stats.espncricinfo.com"
OUTPUT_FILE = "match_data.csv"

# Chosen teams for this assignment:
# India team id = 6
# Australia team id = 2
# class=2 means ODI cricket.
TEAM_1_NAME = "India"
TEAM_2_NAME = "Australia"
TEAM_1_ID = "6"
TEAM_2_ID = "2"
MATCH_CLASS = "2"

RESULTS_URL = (
    "https://stats.espncricinfo.com/ci/engine/team/6.html?"
    "class=2;"
    "opposition=2;"
    "orderby=start;"
    "orderbyad=reverse;"
    "template=results;"
    "type=team;"
    "view=results"
)

def clean_text(value):
    if not value:
        return ""
    return re.sub(r"\s+", " ", value).strip()


def runs_to_int(value):
    if not value:
        return None

    match = re.search(r"\d+", str(value))
    if match:
        return int(match.group())

    return None


def get_soup(url):
    try:
        print(f"Requesting page: {url}")
        response = requests.get(url, headers=HEADERS, timeout=20)
        response.raise_for_status()
        time.sleep(1)
        return BeautifulSoup(response.text, "lxml")

    except requests.exceptions.RequestException as error:
        print(f"Request error: {error}")
        return None


def find_table_containing(soup, required_words):
    if soup is None:
        return None

    for table in soup.find_all("table", class_="engineTable"):
        table_text = table.get_text(" ", strip=True)
        if all(word in table_text for word in required_words):
            return table

    return None


def get_last_10_completed_matches():
    soup = get_soup(RESULTS_URL)
    results_table = find_table_containing(
        soup,
        ["Match results", "Result", "Ground", "Start Date"],
    )

    if results_table is None:
        print("Could not find the match results table.")
        return []

    matches = []

    for row in results_table.find_all("tr", class_="data1"):
        cells = [clean_text(cell.get_text(" ", strip=True)) for cell in row.find_all("td")]

        if len(cells) < 10:
            continue

        result = cells[0].lower()
        venue = cells[7]
        match_date = cells[8]

        # Skip matches that were not completed.
        if result not in ["won", "lost", "tied"]:
            continue

        if result == "won":
            winner = TEAM_1_NAME
        elif result == "lost":
            winner = TEAM_2_NAME
        else:
            winner = "Tied"

        matches.append(
            {
                "date": match_date,
                "team1": TEAM_1_NAME,
                "team2": TEAM_2_NAME,
                "venue": venue,
                "winner": winner,
                "match_key": (match_date, venue),
            }
        )

        if len(matches) == 10:
            break

    print(f"Found {len(matches)} completed matches.")
    return matches


def build_batting_url(team_id, opposition_id, page_number):
    """Create a Statsguru batting innings URL for one team."""
    return (
        "https://stats.espncricinfo.com/ci/engine/stats/index.html?"
        f"class={MATCH_CLASS};"
        f"team={team_id};"
        f"opposition={opposition_id};"
        "template=results;"
        "type=batting;"
        "view=innings;"
        "orderby=start;"
        "orderbyad=reverse;"
        f"page={page_number}"
    )


def scrape_batting_rows_for_team(team_id, opposition_id, team_name, pages_to_scrape=6):
    batting_rows = []

    for page_number in range(1, pages_to_scrape + 1):
        batting_url = build_batting_url(team_id, opposition_id, page_number)
        soup = get_soup(batting_url)

        innings_table = find_table_containing(
            soup,
            ["Innings by innings list", "Player", "Runs", "Ground", "Start Date"],
        )

        if innings_table is None:
            print(f"No batting table found on page {page_number} for {team_name}.")
            continue

        rows = innings_table.find_all("tr", class_="data1")
        print(f"Found {len(rows)} batting rows for {team_name} on page {page_number}.")

        for row in rows:
            cells = [clean_text(cell.get_text(" ", strip=True)) for cell in row.find_all("td")]

            # Expected columns:
            # Player | Runs | Mins | BF | 4s | 6s | SR | Inns | blank |
            # Opposition | Ground | Start Date | blank
            if len(cells) < 12:
                continue

            player_name = cells[0]
            runs_text = cells[1]
            ground = cells[10]
            start_date = cells[11]
            runs = runs_to_int(runs_text)

            if not player_name or runs is None:
                continue

            batting_rows.append(
                {
                    "player": player_name,
                    "runs": runs,
                    "team": team_name,
                    "date": start_date,
                    "venue": ground,
                    "match_key": (start_date, ground),
                }
            )

    return batting_rows


def find_top_scorers(matches):
    all_batting_rows = []

    print("\nScraping batting rows for India...")
    all_batting_rows.extend(
        scrape_batting_rows_for_team(TEAM_1_ID, TEAM_2_ID, TEAM_1_NAME)
    )

    print("\nScraping batting rows for Australia...")
    all_batting_rows.extend(
        scrape_batting_rows_for_team(TEAM_2_ID, TEAM_1_ID, TEAM_2_NAME)
    )

    for match in matches:
        match_key = match["match_key"]
        top_scorer = "N/A"
        top_score = None

        for batting_row in all_batting_rows:
            if batting_row["match_key"] != match_key:
                continue

            # Manual highest-score logic in Python.
            if top_score is None or batting_row["runs"] > top_score:
                top_score = batting_row["runs"]
                top_scorer = batting_row["player"]

        match["top_scorer"] = top_scorer
        match["top_score"] = top_score if top_score is not None else "N/A"

    return matches


# csv export

def save_to_csv(matches):
    clean_rows = []

    for match in matches:
        clean_rows.append(
            {
                "date": match.get("date", "N/A"),
                "team1": match.get("team1", "N/A"),
                "team2": match.get("team2", "N/A"),
                "venue": match.get("venue", "N/A"),
                "winner": match.get("winner", "N/A"),
                "top_scorer": match.get("top_scorer", "N/A"),
                "top_score": match.get("top_score", "N/A"),
            }
        )

    df = pd.DataFrame(
        clean_rows,
        columns=[
            "date",
            "team1",
            "team2",
            "venue",
            "winner",
            "top_scorer",
            "top_score",
        ],
    )

    df.to_csv(OUTPUT_FILE, index=False)

    print(f"\nSaved data to {OUTPUT_FILE}")
    print("\nFinal DataFrame preview:")
    print(df)

def main():
    print("Starting ESPN Cricinfo Statsguru scraper...")
    print("Teams selected: India vs Australia")

    try:
        matches = get_last_10_completed_matches()

        if not matches:
            print("No completed matches found. CSV was not created.")
            return

        matches_with_top_scorers = find_top_scorers(matches)
        save_to_csv(matches_with_top_scorers)

        print("\nScraping completed successfully.")

    except Exception as error:
        print(f"Unexpected error: {error}")


if __name__ == "__main__":
    main()
