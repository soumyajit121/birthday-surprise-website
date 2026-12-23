# Birthday Surprise Website

A Streamlit birthday microsite with a cinematic dark-purple and gold theme, interactive surprise buttons, a personal birthday letter, a photo memory gallery, and a reel-inspired text-mosaic portrait video generator.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Open https://share.streamlit.io.
2. Select this GitHub repository.
3. Set the main file path to `app.py`.
4. Deploy. Streamlit installs packages from `requirements.txt`.

## Add the photo memories
Place the supplied JPG, JPEG, PNG, or WEBP photos in the repository's `assets/` folder. The app reads all supported image files in that folder automatically.

The sidebar lets you personalize the birthday name, sender, message, and subtitle. In the reel section, choose a photo, enter the words that form the portrait, and render/download the MP4.
