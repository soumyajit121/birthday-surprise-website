# Birthday Surprise Website

A Streamlit birthday microsite with a photo gallery, interactive surprise, personal birthday letter, celebratory effects, and a vertical reel-style text-mosaic portrait video generator.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Push `app.py`, `requirements.txt`, and the complete `assets/` folder to your GitHub repository.
2. In Streamlit Community Cloud, select that repository and set the main file path to `app.py`.
3. Deploy. The app installs the packages from `requirements.txt`.
4. If photos are not committed in `assets/`, use the photo uploader on the app page. Uploaded photos are available to the gallery and reel generator for that session.

## Create the reel
Choose a portrait photo, enter the repeated words and headline, set duration and frame rate, then click **Create the reel-style birthday video**. The video uses oversized opening typography, a text-mosaic portrait reveal, pink light sweeps, scanlines, horizontal glitch cuts and a closing title. Download the result as an H.264 MP4.
