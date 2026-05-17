# Augusta Auction — Deployment Guide

## What you're deploying
| Piece | What it does |
|---|---|
| `public/index.html` | The entire frontend app |
| `functions/index.js` | Cloud Function that fetches Masters scores every 5 min |
| Firestore | Real-time database — syncs auction state & scores across all browsers |
| Firebase Hosting | Serves the HTML at a public URL |

Everything lives in Firebase. Free Spark plan is enough for a group of friends.

---

## Step 1 — Create a Firebase project

1. Go to https://console.firebase.google.com
2. Click **Add project** → give it a name like `augusta-auction-2026`
3. Disable Google Analytics (not needed) → **Create project**
4. In the left sidebar click **Firestore Database** → **Create database**
   - Choose **Production mode** (the rules file handles access)
   - Pick any region (us-central1 is fine)

---

## Step 2 — Get your Firebase config

1. In the Firebase console, click the gear icon → **Project settings**
2. Scroll to **Your apps** → click the **</>** (Web) icon → register the app
3. Copy the `firebaseConfig` object — it looks like:
   ```js
   const firebaseConfig = {
     apiKey: "AIza...",
     authDomain: "your-project.firebaseapp.com",
     projectId: "your-project",
     storageBucket: "your-project.appspot.com",
     messagingSenderId: "123456",
     appId: "1:123:web:abc"
   };
   ```
4. Open `public/index.html` and replace the placeholder `firebaseConfig` block (around line 120) with your real values.

---

## Step 3 — Install Firebase CLI

```bash
npm install -g firebase-tools
firebase login
```

---

## Step 4 — Initialize and link the project

From inside the `masters-auction/` folder:

```bash
firebase use --add
# Select your project from the list
# Give it an alias like "default"
```

---

## Step 5 — Install function dependencies

```bash
cd functions
npm install
cd ..
```

---

## Step 6 — Upgrade to Blaze plan (required for Cloud Functions)

Cloud Functions require the Blaze (pay-as-you-go) plan.
For a small friends app you'll almost certainly stay in the **free tier limits**:
- 2M function invocations/month free
- 5 min scheduler = ~12,000 calls during a 6-week tournament = well within free tier

Go to https://console.firebase.google.com → your project → **Upgrade** → Blaze.
You won't be charged unless you go well beyond the free limits.

If you'd rather not upgrade, skip the Cloud Function and manually run the score
fetcher script (see "Manual score refresh" below).

---

## Step 7 — Deploy everything

```bash
# From the masters-auction/ folder:
firebase deploy
```

This deploys:
- The frontend to Firebase Hosting (you'll get a URL like `https://your-project.web.app`)
- The Cloud Function (score fetcher)
- Firestore security rules

Share the URL with your friends. That's it.

---

## Manual score refresh (no Cloud Function)

If you don't want to upgrade to Blaze, you can run your existing Python script
manually and write results to Firestore instead of Google Sheets.

Replace `upload_to_sheets()` in `mastersScores2.py` with this:

```python
import firebase_admin
from firebase_admin import credentials, firestore as fs
import time

def upload_to_firestore(playerData):
    if not firebase_admin._apps:
        cred = credentials.Certificate('/Users/ryan/Scripts/appCreds2.json')
        firebase_admin.initialize_app(cred)
    db = fs.client()

    slim = [{
        'id':           str(p.get('id','')),
        'full_name':    p.get('full_name',''),
        'display_name': p.get('display_name',''),
        'pos':          str(p.get('pos','')),
        'topar':        p.get('topar'),
        'today':        p.get('today'),
        'thru':         str(p.get('thru','')),
        'status':       str(p.get('status','')),
        'teetime':      str(p.get('teetime','')),
        'total':        p.get('total'),
    } for p in playerData]

    db.collection('scores').document('live').set({
        'players': slim,
        'updatedAt': int(time.time() * 1000),
    })
    print(f"Wrote {len(slim)} players to Firestore")
```

Then run `python mastersScores2.py` on a cron job or manually to refresh scores.

---

## Sharing with friends

Just send them the URL. The app:
- Syncs auction state in real time across all browsers
- Lets everyone see bids as they happen
- Updates the timer live on all screens
- Shows live scores on the Scoreboard and My Team tabs

For the auction itself, one person can run it on a shared screen while everyone
has the app open on their phones to track budgets and bids.

---

## Re-running next year

1. Go to Setup → adjust the player list and participants
2. Click **Start Auction** — this resets all state in Firestore
3. Update the scores URL in `functions/index.js` to the 2027 feed when available
