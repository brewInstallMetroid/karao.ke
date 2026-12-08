import json

from django.contrib import messages
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST
from urllib.parse import urlparse

from karao.ke.bl.HelperBL import HelperBL

MAX_RECENT_SONGS = 8
SESSION_KEY = "recently_played_songs"


def hello(request):
    """Render the homepage with only the recently played section."""
    return render(
        request,
        "hello/hello.html",
        {"recent_songs": request.session.get(SESSION_KEY, [])},
    )

def home(request):
    """Render the homepage with only the recently played section."""
    return render(
        request,
        "home/home.html",
    )


def song_queue(request):
    """Show the practice songs and load the selected karaoke video."""
    practice_songs = {
        "sweet-caroline": {
            "title": "Sweet Caroline",
            "artist": "Neil Diamond",
            "youtube_url": "https://www.youtube.com/watch?v=LsOFR-oYB6w",
        },
        "country-roads": {
            "title": "Take Me Home, Country Roads",
            "artist": "John Denver",
            "youtube_url": "https://www.youtube.com/watch?v=qoWPyvpQYzc",
        },
        "a-whole-new-world": {
            "title": "A Whole New World (Duet)",
            "artist": "Disney",
            "youtube_url": "https://www.youtube.com/watch?v=1UXRqj7Lt1E",
        },
        "choosin-texas": {
            "title": "Choosin' Texas",
            "artist": "Ella Langley",
            "youtube_url": "https://www.youtube.com/watch?v=1tMfXhSHLOc",
        },
        "pink-pony-club": {
            "title": "Pink Pony Club",
            "artist": "Chappell Roan",
            "youtube_url": "https://www.youtube.com/watch?v=q64tlyemsHw",
        },
        "livin-on-a-prayer": {
            "title": "Livin' on a Prayer",
            "artist": "Bon Jovi",
            "youtube_url": "https://www.youtube.com/watch?v=OP-Zcq5DlcI",
        },
        "hello-i-love-you": {
			"title": "Hello, I Love You",
			"artist": "The Doors",
			"youtube_url": "https://www.youtube.com/watch?v=aMMffVRrkoo",
        },
        "dynamite": {
			"title": "Dynamite",
			"artist": "Taio Cruz",
			"youtube_url": "https://www.youtube.com/watch?v=f3W_voCxj6c",
        },
        "my-name-is-jonas": {
			"title": "My Name is Jonas",
			"artist": "Weezer",
			"youtube_url": "https://www.youtube.com/watch?v=QGlkokcqb-U",
        },
        "purple-rain": {
			"title": "Purple Rain",
			"artist": "Prince",
			"youtube_url": "https://www.youtube.com/watch?v=UYWfApIdFjg",
        },
    }

    selected_song = practice_songs.get(request.GET.get("song"))
    video_id = None
    if selected_song:
        video_id = HelperBL.get_youtube_video_id(selected_song["youtube_url"])

    return render(
        request,
        "queue.html",
        {
            "practice_songs": practice_songs,
            "selected_song": selected_song,
            "video_id": video_id,
        },
    )


@require_POST
def record_recent_song(request):
    """Record a song after the voice-selection flow has selected and played it.

    The voice-selection code should POST `title` and `youtube_url` here.
    """
    if request.content_type == "application/json":
        try:
            payload = json.loads(request.body or b"{}")
        except (json.JSONDecodeError, UnicodeDecodeError):
            return JsonResponse({"ok": False, "error": "Invalid JSON."}, status=400)
    else:
        payload = request.POST

    title = str(payload.get("title", "")).strip()[:100]
    youtube_url = str(payload.get("youtube_url", "")).strip()[:500]
    video_id = HelperBL.get_youtube_video_id(youtube_url)

    if not title or not video_id:
        return JsonResponse(
            {"ok": False, "error": "A song title and valid YouTube link are required."},
            status=400,
        )

    song = {
        "title": title,
        "youtube_url": f"https://www.youtube.com/watch?v={video_id}",
        "video_id": video_id,
    }
    recent_songs = request.session.get(SESSION_KEY, [])
    recent_songs = [item for item in recent_songs if item.get("video_id") != video_id]
    recent_songs.insert(0, song)
    request.session[SESSION_KEY] = recent_songs[:MAX_RECENT_SONGS]
    request.session.modified = True

    if request.content_type == "application/json":
        return JsonResponse({"ok": True, "recent_songs": request.session[SESSION_KEY]})

    messages.success(request, f'Added "{title}" to Recently Played.')
    return redirect("home")


@require_POST
def clear_recent(request):
    """Clear the recently played list for the current browser session."""
    request.session.pop(SESSION_KEY, None)
    messages.success(request, "Recently played songs have been cleared.")
    return redirect("hello")


'''
DEPRECATED CODE

(mobile routing)
    hlpr = HelperBL(request)

    if not hlpr.userIsMobile:
        return render(
            request,
            "hello/hello.html",
            {"recent_songs": request.session.get(SESSION_KEY, [])},
        )
    else:
        # TODO:: add genuine template for mobile devices
        return render(
            request,
            "hello/hello.html",
            {"recent_songs": request.session.get(SESSION_KEY, [])},
        )

(moved to helper cls)
def get_youtube_video_id(url):
    """Return a YouTube video ID from common YouTube URL formats."""
    try:
        parsed = urlparse((url or "").strip())
    except (AttributeError, ValueError):
        return None
'''


