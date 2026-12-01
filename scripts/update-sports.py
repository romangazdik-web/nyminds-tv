#!/usr/bin/env python3
"""NYMIND OS factual TV sports feed. Uses ESPN scores/schedules, never fabricates events."""
import json
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

PRAGUE = ZoneInfo("Europe/Prague")
NOW = datetime.now(timezone.utc)
LOCAL = NOW.astimezone(PRAGUE)
DAY = LOCAL.date()
LEAGUES = (
    ("uefa.champions", "Liga mistrů", 0),
    ("eng.1", "Premier League", 1),
    ("esp.1", "La Liga", 2),
    ("ger.1", "Bundesliga", 3),
    ("ita.1", "Serie A", 4),
    ("cze.1", "Česká liga", 5),
)
ROOT = "https://site.api.espn.com/apis/site/v2/sports"
OUTPUT = Path("data/sports.json")
def get(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "NymindOS-SportsFeed/1.0"})
        with urllib.request.urlopen(req, timeout=14) as r:
            return json.load(r)
    except Exception as exc:
        print("Source unavailable", url, repr(exc))
        return None

def parse(source, kind, league, priority):
    out=[]
    for event in (source or {}).get("events", []):
        try:
            utc = datetime.fromisoformat(event["date"].replace("Z", "+00:00"))
            local = utc.astimezone(PRAGUE)
            if kind == "football":
                if local.date() != DAY:
                    continue
            elif not (DAY <= local.date() <= DAY + timedelta(days=1)):
                continue
            if kind == "nhl" and local.date() > DAY and local.hour > 10:
                continue
            teams = event["competitions"][0]["competitors"]
            home = next((p for p in teams if p.get("homeAway") == "home"), teams[0])
            away = next((p for p in teams if p.get("homeAway") == "away"), teams[-1])
            name = lambda x: x["team"].get("shortDisplayName") or x["team"].get("displayName") or x["team"].get("name") or ""
            status = event.get("status", {}).get("type", {})
            state = status.get("state", "pre")
            home_score = str(home.get("score") or "0")
            away_score = str(away.get("score") or "0")
            score = home_score + ":" + away_score if state in ("in", "post") else ""
            clock = "ŽIVĚ" if state == "in" else "KONEC" if state == "post" else ("zítra " if local.date() > DAY else "") + local.strftime("%H:%M")
            out.append({
                "id": str(event["id"]), "kind": kind, "league": league,
                "weight": priority, "date": utc.isoformat(),
                "label": (name(away)+" – "+name(home))[:90],
                "clock": clock, "score": score, "live": state == "in", "state": state,
            })
        except (KeyError, ValueError, IndexError, TypeError):
            continue
    return out

def unique(rows):
    used=set()
    out=[]
    rows.sort(key=lambda x: (not x["live"], x["state"]!="pre", x["weight"], x["date"]))
    for row in rows:
        if row["id"] not in used:
            used.add(row["id"])
            out.append(row)
    return out

foot, nhl = [], []
failures=0
for slug, league, order in LEAGUES:
    data = get(f"{ROOT}/soccer/{slug}/scoreboard?dates={LOCAL:%Y%m%d}")
    if data is None: failures+=1
    else: foot.extend(parse(data,"football",league,order))
for dt in (LOCAL, LOCAL-timedelta(days=1)):
    data = get(f"{ROOT}/hockey/nhl/scoreboard?dates={dt:%Y%m%d}")
    if data is None: failures+=1
    else: nhl.extend(parse(data,"nhl","NHL",0))
if failures >= len(LEAGUES) + 2:
    raise SystemExit("All sports sources failed; retaining last successful feed.")
payload = {
    "source": "ESPN scoreboards (public, unofficial API)",
    "local_day": str(DAY),
    "generated_at": NOW.replace(minute=0, second=0, microsecond=0).isoformat(),
    "partial": failures > 0,
    "football": unique(foot)[:40],
    "nhl": unique(nhl)[:40],
}
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":"), indent=2)+"\n")
print("SPORTS:",len(payload["football"]),"football,",len(payload["nhl"]),"NHL; partial =",payload["partial"])
