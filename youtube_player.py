import streamlit as st
import re

class YouTubePlayer:
    def __init__(self, video_url):
        self.video_url = video_url

    def render(self):
        
        video_id = self.extract_video_id(self.video_url)
        if video_id:
            st.video(f"https://www.youtube.com/watch?v={video_id}")
        else:
            st.error("Invalid YouTube URL")

    def extract_video_id(self, url):
        regex = r"(?:https?:\/\/)?(?:www\.)?(?:youtube\.com\/(?:[^\/\n\s]+\/\S+\/|(?:v|e(?:mbed)?)\/|.*[?&]v=)|youtu\.be\/)([a-zA-Z0-9_-]{11})"
        match = re.search(regex, url)
        return match.group(1) if match else None