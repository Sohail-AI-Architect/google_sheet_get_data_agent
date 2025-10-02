
import requests, csv, io
from agents import function_tool

# ✅ Google Sheet CSV URL
CSV_URL = "https://docs.google.com/spreadsheets/d/e/2PACX-1vRyVNLyTSCqZbbIn6ScnTvbmXYuKRR8DhCYRg93S5O-U-vRtJHOU2hWwG55MwfHdpW20KkrNt9UZSM-/pub?gid=0&single=true&output=csv"

@function_tool
def fetch_user_data() -> list:
    """📥 Fetch all user data from Google Sheet CSV"""
    print("call---->fetch_user_data")
    try:
        resp = requests.get(CSV_URL, timeout=20)
        resp.raise_for_status()
        f = io.StringIO(resp.text)
        reader = csv.DictReader(f)
        data = []
        seen_ids = set()
        for row in reader:
            uid = row.get("ID", "").strip()
            if uid in seen_ids:
                continue
            seen_ids.add(uid)
            data.append({
                "id": uid,
                "name": row.get("Name", "").strip(),
                "email": row.get("Email", "").strip(),
                "phone": row.get("Phone", "").strip(),
                "website": row.get("Website", "").strip()
            })
        print(f"✅ Total users fetched: {len(data)}")
        return data
    except Exception as e:
        print("❌ Data fetch failed:", str(e))
        return []

@function_tool
def fetch_user_data_by_id(id: int) -> dict:
    """🔍 Fetch single user by ID from Google Sheet CSV"""
    print("call---->fetch_user_data_by_id")
    try:
        resp = requests.get(CSV_URL, timeout=20)
        resp.raise_for_status()
        f = io.StringIO(resp.text)
        reader = csv.DictReader(f)
        seen_ids = set()
        for row in reader:
            uid = row.get("ID", "").strip()
            if uid in seen_ids:
                continue
            seen_ids.add(uid)
            if uid == str(id).strip():
                user = {
                    "id": uid,
                    "name": row.get("Name", "").strip(),
                    "email": row.get("Email", "").strip(),
                    "phone": row.get("Phone", "").strip(),
                    "website": row.get("Website", "").strip()
                }
                print(f"✅ User found: {user['name']}")
                return user
        print(f"⚠️ Maaf kijiye, user ID {id} ka data nahi mila.")
        return {}
    except Exception as e:
        print(f"❌ Error while fetching user ID {id}: {str(e)}")
        return {}