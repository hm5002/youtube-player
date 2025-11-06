# Streamlit YouTube Player

This project is a Streamlit application that allows users to play YouTube videos directly within the app. It provides a simple interface for entering video URLs and watching videos seamlessly.

## Project Structure

```
streamlit-youtube-player
├── src
│   ├── app.py                # Main entry point of the Streamlit application
│   ├── pages
│   │   └── player.py         # Player page for video playback
│   ├── components
│   │   └── youtube_player.py  # YouTube player component
│   ├── utils
│   │   └── youtube.py        # Utility functions for handling YouTube data
│   └── styles.css            # Custom CSS styles for the application
├── requirements.txt           # Project dependencies
├── .streamlit
│   └── config.toml           # Streamlit configuration settings
├── .gitignore                 # Files and directories to ignore by Git
└── README.md                  # Project documentation
```

## Setup Instructions

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd streamlit-youtube-player
   ```

2. **Create a virtual environment:**
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install the required dependencies:**
   ```
   pip install -r requirements.txt
   ```

4. **Run the application:**
   ```
   streamlit run src/app.py
   ```

## Usage

- Open the application in your web browser.
- Enter a valid YouTube video URL in the input field.
- Click the play button to watch the video.

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any suggestions or improvements.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.