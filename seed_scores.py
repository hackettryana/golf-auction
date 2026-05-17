import firebase_admin
from firebase_admin import credentials, firestore
import time

cred = credentials.Certificate('/Users/ryan/Scripts/MastersApp/masterfulAuctionCreds.json')
firebase_admin.initialize_app(cred)
db = firestore.client()

# Sample player data matching what the Cloud Function writes
# Names match the players in the auction app
sample_players = [
    {"id": "46046", "full_name": "Scottie Scheffler",    "display_name": "SCHEFFLER",  "pos": "1",  "topar": -11, "today": -4, "thru": "F",  "status": "F", "teetime": "", "total": 277},
    {"id": "28237", "full_name": "Rory McIlroy",          "display_name": "MCILROY",    "pos": "2",  "topar": -12, "today": -1, "thru": "F",  "status": "F", "teetime": "", "total": 276},
    {"id": "34363", "full_name": "Tyrrell Hatton",        "display_name": "HATTON",     "pos": "T3", "topar": -10, "today": -6, "thru": "F",  "status": "F", "teetime": "", "total": 278},
    {"id": "34098", "full_name": "Russell Henley",        "display_name": "HENLEY",     "pos": "T3", "topar": -10, "today": -4, "thru": "F",  "status": "F", "teetime": "", "total": 278},
    {"id": "22405", "full_name": "Justin Rose",           "display_name": "ROSE",       "pos": "T3", "topar": -10, "today": -2, "thru": "F",  "status": "F", "teetime": "", "total": 278},
    {"id": "57366", "full_name": "Cameron Young",         "display_name": "YOUNG",      "pos": "T3", "topar": -10, "today":  1, "thru": "F",  "status": "F", "teetime": "", "total": 278},
    {"id": "50525", "full_name": "Collin Morikawa",       "display_name": "MORIKAWA",   "pos": "T7", "topar":  -9, "today": -4, "thru": "F",  "status": "F", "teetime": "", "total": 279},
    {"id": "47504", "full_name": "Sam Burns",             "display_name": "BURNS",      "pos": "T7", "topar":  -9, "today":  1, "thru": "F",  "status": "F", "teetime": "", "total": 279},
    {"id": "48081", "full_name": "Xander Schauffele",     "display_name": "SCHAUFFELE", "pos": "T9", "topar":  -8, "today": -4, "thru": "F",  "status": "F", "teetime": "", "total": 280},
    {"id": "39977", "full_name": "Max Homa",              "display_name": "HOMA",       "pos": "T9", "topar":  -8, "today": -5, "thru": "F",  "status": "F", "teetime": "", "total": 280},
    {"id": "52955", "full_name": "Ludvig Åberg",          "display_name": "ÅBERG",      "pos": "T11","topar":  -7, "today": -3, "thru": "F",  "status": "F", "teetime": "", "total": 281},
    {"id": "47959", "full_name": "Bryson DeChambeau",     "display_name": "DECHAMBEAU", "pos": "T11","topar":  -6, "today":  1, "thru": "F",  "status": "F", "teetime": "", "total": 282},
    {"id": "30911", "full_name": "Tommy Fleetwood",       "display_name": "FLEETWOOD",  "pos": "T13","topar":  -4, "today":  4, "thru": "F",  "status": "F", "teetime": "", "total": 284},
    {"id": "34098", "full_name": "Hideki Matsuyama",      "display_name": "MATSUYAMA",  "pos": "T13","topar":  -5, "today": -3, "thru": "F",  "status": "F", "teetime": "", "total": 283},
    {"id": "35891", "full_name": "Brooks Koepka",         "display_name": "KOEPKA",     "pos": "T15","topar":  -5, "today": -1, "thru": "F",  "status": "F", "teetime": "", "total": 283},
    {"id": "22789", "full_name": "Jordan Spieth",         "display_name": "SPIETH",     "pos": "T15","topar":  -5, "today": -4, "thru": "F",  "status": "F", "teetime": "", "total": 283},
    {"id": "48081", "full_name": "Viktor Hovland",        "display_name": "HOVLAND",    "pos": "T17","topar":  -4, "today": -5, "thru": "F",  "status": "F", "teetime": "", "total": 284},
    {"id": "52689", "full_name": "Maverick McNealy",      "display_name": "MCNEALY",    "pos": "T17","topar":  -4, "today": -5, "thru": "F",  "status": "F", "teetime": "", "total": 284},
    {"id": "47483", "full_name": "Patrick Reed",          "display_name": "REED",       "pos": "T19","topar":  -5, "today":  1, "thru": "F",  "status": "F", "teetime": "", "total": 283},
    {"id": "35296", "full_name": "Justin Thomas",         "display_name": "THOMAS",     "pos": "T19","topar":  -3, "today":  1, "thru": "F",  "status": "F", "teetime": "", "total": 285},
    {"id": "33667", "full_name": "Akshay Bhatia",         "display_name": "BHATIA",     "pos": "T21","topar":  -2, "today":  0, "thru": "F",  "status": "F", "teetime": "", "total": 286},
    {"id": "63454", "full_name": "Jake Knapp",            "display_name": "KNAPP",      "pos": "T21","topar":  -7, "today": -2, "thru": "F",  "status": "F", "teetime": "", "total": 281},
    {"id": "20848", "full_name": "Robert MacIntyre",      "display_name": "MACINTYRE",  "pos": "T23","topar":   7, "today":  0, "thru": "F",  "status": "F", "teetime": "", "total": 295},
    {"id": "46879", "full_name": "Si Woo Kim",            "display_name": "KIM",        "pos": "T23","topar":   4, "today":  0, "thru": "F",  "status": "F", "teetime": "", "total": 292},
    {"id": "35296", "full_name": "Russell Henley",        "display_name": "HENLEY",     "pos": "T25","topar":  -2, "today":  2, "thru": "F",  "status": "F", "teetime": "", "total": 286},
    {"id": "52000", "full_name": "Chris Gotterup",        "display_name": "GOTTERUP",   "pos": "T25","topar":  -2, "today":  1, "thru": "F",  "status": "F", "teetime": "", "total": 286},
    {"id": "55000", "full_name": "Nicolai Højgaard",      "display_name": "HOJGAARD",   "pos": "T27","topar":   6, "today":  0, "thru": "F",  "status": "F", "teetime": "", "total": 294},
    {"id": "56000", "full_name": "Jason Day",             "display_name": "DAY",        "pos": "T27","topar":  -5, "today":  3, "thru": "F",  "status": "F", "teetime": "", "total": 283},
    {"id": "57000", "full_name": "Patrick Cantlay",       "display_name": "CANTLAY",    "pos": "T29","topar":  -5, "today":  1, "thru": "F",  "status": "F", "teetime": "", "total": 283},
    {"id": "58000", "full_name": "Sepp Straka",           "display_name": "STRAKA",     "pos": "T29","topar":   2, "today":  4, "thru": "F",  "status": "F", "teetime": "", "total": 290},
    {"id": "59000", "full_name": "Corey Conners",         "display_name": "CONNERS",    "pos": "T31","topar":   6, "today":  3, "thru": "F",  "status": "F", "teetime": "", "total": 294},
    {"id": "60000", "full_name": "Cameron Smith",         "display_name": "SMITH",      "pos": "T31","topar":   7, "today":  0, "thru": "F",  "status": "C", "teetime": "", "total": 295},
    {"id": "61000", "full_name": "Shane Lowry",           "display_name": "LOWRY",      "pos": "T33","topar":  -1, "today":  8, "thru": "F",  "status": "F", "teetime": "", "total": 287},
    {"id": "62000", "full_name": "Adam Scott",            "display_name": "SCOTT",      "pos": "T33","topar":  -2, "today": -2, "thru": "F",  "status": "F", "teetime": "", "total": 286},
    {"id": "63000", "full_name": "Min Woo Lee",           "display_name": "LEE",        "pos": "T35","topar":  11, "today":  0, "thru": "F",  "status": "C", "teetime": "", "total": 299},
    {"id": "64000", "full_name": "Matt Fitzpatrick",      "display_name": "FITZPATRICK","pos": "T35","topar":  -4, "today": -1, "thru": "F",  "status": "F", "teetime": "", "total": 284},
    {"id": "65000", "full_name": "J.J. Spaun",            "display_name": "SPAUN",      "pos": "T37","topar":   5, "today":  0, "thru": "F",  "status": "F", "teetime": "", "total": 293},
    {"id": "66000", "full_name": "Jon Rahm",              "display_name": "RAHM",       "pos": "T37","topar":   1, "today": -4, "thru": "F",  "status": "F", "teetime": "", "total": 289},
    {"id": "67000", "full_name": "Harris English",        "display_name": "ENGLISH",    "pos": "T39","topar":  -1, "today":  0, "thru": "F",  "status": "F", "teetime": "", "total": 287},
    {"id": "68000", "full_name": "Jacob Bridgeman",       "display_name": "BRIDGEMAN",  "pos": "T39","topar":   2, "today":  4, "thru": "F",  "status": "F", "teetime": "", "total": 290},
    {"id": "69000", "full_name": "Rasmus Højgaard",       "display_name": "HOJGAARD2",  "pos": "T41","topar":  10, "today":  5, "thru": "F",  "status": "F", "teetime": "", "total": 298},
    {"id": "70000", "full_name": "Marco Penge",           "display_name": "PENGE",      "pos": "T41","topar":   6, "today":  6, "thru": "F",  "status": "F", "teetime": "", "total": 294},
    {"id": "71000", "full_name": "Alex Noren",            "display_name": "NOREN",      "pos": "T43","topar":  -1, "today": -2, "thru": "F",  "status": "F", "teetime": "", "total": 287},
    {"id": "72000", "full_name": "Keegan Bradley",        "display_name": "BRADLEY",    "pos": "T43","topar":  -3, "today": -6, "thru": "F",  "status": "F", "teetime": "", "total": 285},
    {"id": "73000", "full_name": "Daniel Berger",         "display_name": "BERGER",     "pos": "T45","topar":   8, "today":  0, "thru": "F",  "status": "C", "teetime": "", "total": 296},
    {"id": "74000", "full_name": "Gary Woodland",         "display_name": "WOODLAND",   "pos": "T45","topar":   0, "today": -6, "thru": "F",  "status": "F", "teetime": "", "total": 288},
    {"id": "75000", "full_name": "Kurt Kitayama",         "display_name": "KITAYAMA",   "pos": "T47","topar":   7, "today":  0, "thru": "F",  "status": "F", "teetime": "", "total": 295},
    {"id": "76000", "full_name": "Sungjae Im",            "display_name": "IM",         "pos": "T47","topar":   3, "today":  5, "thru": "F",  "status": "F", "teetime": "", "total": 291},
    {"id": "77000", "full_name": "Ryan Gerard",           "display_name": "GERARD",     "pos": "T49","topar":   1, "today":  5, "thru": "F",  "status": "F", "teetime": "", "total": 289},
    {"id": "78000", "full_name": "Ben Griffin",           "display_name": "GRIFFIN",    "pos": "T49","topar":   0, "today":  5, "thru": "F",  "status": "F", "teetime": "", "total": 288},
]

db.collection('scores').document('live').set({
    'players': sample_players,
    'updatedAt': int(time.time() * 1000),
})

print(f"✅ Seeded {len(sample_players)} players to Firestore scores/live")
print("Open your app and check the Scoreboard and My Team tabs.")
