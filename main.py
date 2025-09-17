import logging
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
import spotipy
from spotipy import SpotifyException
from spotipy.oauth2 import SpotifyOAuth
from datetime import datetime
import os

load_dotenv()

BILLBOARD_BASE_URL = "https://www.billboard.com/charts/hot-100/"
BILLBOARD_HEADER = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                                  "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"}

SPOTIPY_CLIENT_ID = os.getenv('SPOTIPY_CLIENT_ID')
SPOTIPY_CLIENT_SECRET = os.getenv('SPOTIPY_CLIENT_SECRET')
SPOTIPY_REDIRECT_URI = os.getenv('SPOTIPY_REDIRECT_URI')

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=SPOTIPY_CLIENT_ID,
    client_secret=SPOTIPY_CLIENT_SECRET,
    redirect_uri=SPOTIPY_REDIRECT_URI,
    scope="user-library-read playlist-modify-public playlist-modify-private"
))
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("Music_Time_Machine.log")
    ]
)

def get_billboard_top_100(date):
    ''' get billboard top 100 songs by given date
        :param - date
        :return - tuple of song list and artist list '''
    url_with_date = f"{BILLBOARD_BASE_URL}{date}/"
    logging.info(f"Searching for Billboard Top 100 for {date}")
    try:
        response = requests.get(url_with_date, headers=BILLBOARD_HEADER)
        billboard_webpage = response.text
        soup = BeautifulSoup(billboard_webpage, "html.parser")
        all_entries = soup.find_all(name="li", class_="o-chart-results-list__item")
        song_list = []
        artist_list = []
        logging.info("Searching for songs & artists...")
        for entries in all_entries:
            song_entry = entries.find(name="h3", class_="c-title")
            if song_entry:
                song = song_entry.get_text().strip()
                song_list.append(song)
            else:
                continue
            artist_entry = entries.find(name="span", class_="c-label")
            artist = artist_entry.get_text().strip() if artist_entry else "Unknown Artist"
            artist_list.append(artist)
        logging.info(f"Appended {len(song_list)} songs to the list")
        logging.info(f"Appended {len(artist_list)} artists to the list")
        return song_list, artist_list
    except requests.RequestException as ex:
        logging.error(f"Failed to fetch Billboard data: {str(ex)}")
        return [], []

def search_tracks(song_list, artist_list, date):
    '''
    Search tracks for given songs name, artists name and date
    :param song_list:
    :param artist_list:
    :param date:
    :return: list contains song uris
    '''
    track_uris=[]

    logging.info("Searching for songs in Spotify")
    try:
        for song, artist in zip(song_list, artist_list):
            # Split artist to handle "Featuring" for better Spotify search
            main_artist = artist.split(" Featuring ")[0].split(" & ")[0]
            track_artist_query = f"track:{song} artist:{main_artist} year:{date[:4]}"
            results = sp.search(q=track_artist_query, limit=1, offset=0, type="track",
                    market=None)
            if results["tracks"]["items"]:
                track_uris.append(results['tracks']['items'][0]["uri"])
            else:
                logging.info(f"No Spotify match for {song} by {main_artist}")
        logging.info(f"Appended {len(track_uris)} songs details")
        return track_uris
    except SpotifyException as ex:
        logging.error(f"Spotify search error {str(ex)}")
        return []

def get_user_id():
    '''
    Search for current user_id
    :return: user_id
    '''
    logging.info("Searching for current user id...")
    try:
        user_info = sp.current_user()
        user_id = user_info["id"]
        logging.info("Fetched user id")
        return user_id
    except SpotifyException as ex:
        logging.error(f"Failed to fetch user id - {str(ex)}")
        return []

def create_new_playlist(date, user_id):
    '''
    create new playlist for current user
    :param date:
    :param user_id:
    :return: playlist_id
    '''
    logging.info("Creating a new playlist..")
    playlist_name= f"Billboard Top 100 for {date}"
    try:
        my_new_playlist = sp.user_playlist_create(user=user_id, name=playlist_name, public=True, collaborative=False)
        logging.info(f"Playlist created successfully, name - {playlist_name}, id - {my_new_playlist['id']}")
        return my_new_playlist["id"]
    except SpotifyException as ex:
        logging.error(f"Failed to create new playlist - {str(ex)}")
        return []

def add_tracks_to_playlist(playlist_id, song_uri_list):
    '''
    add tracks for playlists
    :param playlist_id:
    :param song_uri_list:
    :return: None
    '''
    logging.info(f"Adding {len(song_uri_list)} tracks to playlist {playlist_id}")
    try:
        sp.playlist_add_items(playlist_id=playlist_id, items=song_uri_list, position=None)
        my_playlist = sp.playlist(playlist_id=playlist_id, fields=None, market=None)
        total_tracks = my_playlist["tracks"]["total"]
        logging.info(f"Added {total_tracks} tracks to the playlist")
    except SpotifyException as ex:
        logging.error(f"Error at {str(ex)}")

def main():
    date = input("Which year would you want to travel to?, Type the date in YYYY-MM-DD formate")
    try:
        input_date = datetime.strptime(date, "%Y-%m-%d")
        if input_date > datetime.now():
            logging.error("Date is in the future. Please enter a past date.")
            return
    except ValueError:
        logging.error("Invalid date formate. Please inter date in YYYY-MM-DD formate")
    song_list, artist_list = get_billboard_top_100(date)
    if not song_list or not artist_list:
        logging.error("No songs or artists found. Exiting.")
        return
    song_uri_list = search_tracks(song_list, artist_list, date)
    if not song_uri_list:
        logging.warning("No tracks found on Spotify. Playlist will be empty.")
        return
    user_id = get_user_id()
    playlist_id = create_new_playlist(date, user_id)
    if not playlist_id:
        logging.error("Failed to create playlist. Exiting.")
        return
    add_tracks_to_playlist(playlist_id, song_uri_list)

if __name__ == "__main__":
    main()








