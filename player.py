from streamlit import st
from src.components.youtube_player import YouTubePlayer

def player_page():
    st.title("YouTube Video Player")
    
    video_url = st.text_input("Enter YouTube Video URL:")
    
    if video_url:
        player = YouTubePlayer(video_url)
        player.render()

if __name__ == "__main__":
    player_page()