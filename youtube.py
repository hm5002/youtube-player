def validate_youtube_url(url):
    """Validate if the provided URL is a valid YouTube URL."""
    youtube_regex = r'(https?://)?(www\.)?(youtube\.com/watch\?v=|youtu\.be/)([a-zA-Z0-9_-]{11})'
    match = re.match(youtube_regex, url)
    return match is not None

def extract_video_id(url):
    """Extract the video ID from a valid YouTube URL."""
    if validate_youtube_url(url):
        if 'youtube.com/watch?v=' in url:
            return url.split('v=')[1][:11]
        elif 'youtu.be/' in url:
            return url.split('/')[-1][:11]
    return None

def is_valid_video_id(video_id):
    """Check if the provided video ID is valid."""
    return len(video_id) == 11 and all(c in 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_- ' for c in video_id)