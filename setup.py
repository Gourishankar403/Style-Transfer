"""Run once to download all style paintings: python setup.py"""
import urllib.request
import os

os.makedirs("styles", exist_ok=True)

PAINTINGS = {
    "starry_night.jpg": "https://upload.wikimedia.org/wikipedia/commons/thumb/e/ea/Van_Gogh_-_Starry_Night_-_Google_Art_Project.jpg/1280px-Van_Gogh_-_Starry_Night_-_Google_Art_Project.jpg",
    "the_scream.jpg":   "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c5/Edvard_Munch%2C_1893%2C_The_Scream%2C_oil%2C_tempera_and_pastel_on_cardboard%2C_91_x_73_cm%2C_National_Gallery_of_Norway.jpg/800px-Edvard_Munch%2C_1893%2C_The_Scream%2C_oil%2C_tempera_and_pastel_on_cardboard%2C_91_x_73_cm%2C_National_Gallery_of_Norway.jpg",
    "kandinsky.jpg":    "https://upload.wikimedia.org/wikipedia/commons/thumb/b/b4/Vassily_Kandinsky%2C_1913_-_Composition_7.jpg/1280px-Vassily_Kandinsky%2C_1913_-_Composition_7.jpg",
    "great_wave.jpg":   "https://upload.wikimedia.org/wikipedia/commons/thumb/a/a5/Tsunami_by_hokusai_19th_century.jpg/1280px-Tsunami_by_hokusai_19th_century.jpg",
    "mosaic.jpg":       "https://www.google.com/url?sa=i&url=https%3A%2F%2Fstudy.com%2Facademy%2Flesson%2Fwhat-is-mosaic-art-history-design.html&psig=AOvVaw1sdCcixpSaYoKG0TwFFIjm&ust=1773132293461000&source=images&cd=vfe&opi=89978449&ved=0CBQQjRxqFwoTCMiamNe2kpMDFQAAAAAdAAAAABAE",
}

for fname, url in PAINTINGS.items():
    dest = f"styles/{fname}"
    if os.path.exists(dest):
        print(f"✓ {fname} already exists, skipping")
        continue
    print(f"↓ Downloading {fname}...")
    urllib.request.urlretrieve(url, dest)
    print(f"✓ Saved")

print("\n✅ All done! Now run: streamlit run app.py")