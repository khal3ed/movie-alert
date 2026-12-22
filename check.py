import os, urllib.request

URL = "https://egy.voxcinemas.com/showtimes?c=city-centre-almaza&m=avengers-doomsday-infinity-vision"   # cinema page
MOVIE = "Avengers: Doomsday (Infinity Vision)"                 # title as the site writes it

def send(message):
    urllib.request.urlopen(urllib.request.Request(
        "https://ntfy.sh/" + os.environ["NTFY_TOPIC"],
        data=message.encode(),
        headers={"Priority": "urgent", "Click": URL}))

if os.environ.get("TEST") == "true":
    send("Test alert")
else:
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
    page = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore")
    if MOVIE.lower() in page.lower():
        send("The movie is listed. Check booking now!")
