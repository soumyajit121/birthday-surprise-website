# A Little Universe for You — Cinematic Birthday Website

A full-screen birthday experience built with Streamlit as a lightweight host for a custom HTML/CSS/Canvas/JavaScript film. It has no sidebar and starts playing automatically when the page opens.

## What's inside

- An automatically directed, six-scene birthday sequence (about 47 seconds).
- Full-screen cinematic typography, a moving text wall, falling birthday words and a portrait reconstructed from a dense text mosaic.
- Automatic cross-fade slideshow using all ten uploaded photos, plus a scrapbook-style ten-photo constellation.
- Starfield, floating dust and hearts, confetti, film grain, scanlines, light leaks, neon sweeps, RGB/glitch flashes, parallax, Ken Burns movement, a progress timeline and a final birthday reveal.
- Mobile-responsive layout, a replay control and an optional synthesized chime. Audio is opt-in because browsers block sound that starts without a user gesture.

## Deploy

Choose this GitHub repository, branch `main`, and main file `app.py` in Streamlit Community Cloud. The deployed app reads the bundled HTML template and ten-photo archive directly from the repository. No photo upload or sidebar configuration is needed.

## Personalize

Edit `BIRTHDAY_NAME`, `SENDER_LINE`, and `OPENING_LINE` near the top of `app.py`.
