# 🎵 Music Time Machine (Billboard → Spotify)

A Python script that creates Spotify playlists from historical Billboard Hot 100 charts, allowing users to "travel back in time" to enjoy top songs from any past date.

> Educational project inspired by a Udemy Python course. Built with Python, Requests, BeautifulSoup, and Spotipy.

---

## ✨ Features
- Scrapes **Billboard Hot 100** for a given `YYYY-MM-DD` date
- Finds matching tracks on **Spotify** (by title, main artist, and year)
- Creates a new playlist in your account and adds the tracks
- Detailed logging to `Music_Time_Machine.log`

---

## 🧰 Tech Stack
- **Python**: Requests, BeautifulSoup, python-dotenv, Spotipy
- **APIs / Data**: Spotify Web API, Billboard (web scraping)

---

## 🚀 Getting Started

### Prerequisites
- Python **3.9+**
- A **Spotify Developer** app (Client ID/Secret + Redirect URI)

### Installation
```bash
git clone https://github.com/<your-username>/MusicalTimeMachine.git
cd MusicalTimeMachine
Install Dependencies:
pip install requests beautifulsoup4 spotipy python-dotenv

###Configuration

Create a .env in the project root:

SPOTIPY_CLIENT_ID=your_client_id_here
SPOTIPY_CLIENT_SECRET=your_client_secret_here
SPOTIPY_REDIRECT_URI=http://localhost:8888/callback


Ensure the Redirect URI exactly matches the one in your Spotify Dashboard app settings.

▶️ Usage

Run the script and enter any past date:

python main.py


*Input example:

2020-08-15


##What happens:

Fetches Billboard Hot 100 for the date

Searches Spotify for each track

Creates a playlist named Billboard Top 100 for <date>

Adds all found tracks to the playlist

Logs are saved to: Music_Time_Machine.log


🧪 Notes & Troubleshooting

Future dates are rejected. Use a past YYYY-MM-DD.

Not all songs are available in Spotify (region/availability); misses are logged.

Auth errors? Re-check .env values and Redirect URI settings.

Billboard site changes may require updating the HTML selectors.

🛡️ Security

Keep secrets in .env and add it to .gitignore.

Example .gitignore:

.env
*.log
__pycache__/
.venv/

🗺️ Roadmap

Save scraped chart data to a CSV file.
Support multiple date inputs for batch playlist creation.
Improve Spotify search accuracy for complex artist names.

🙌 Acknowledgments

**Udemy course inspiration

**Spotipy & Spotify Web API

**Billboard Hot 100

📜 License

MIT © <Anuruddika P>

👋 Contact

Anuruddika Punchihewage
Email: anuruddika.codes@gmail.com · LinkedIn: linkedin.com/in/anuruddika-p-883372385
