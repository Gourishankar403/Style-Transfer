# Neural Style Transfer

A Streamlit app that re-paints your photos in the style of famous artworks using deep learning. Upload a photo, pick a painting, and get back an image that looks like the painting painted it.

e AI, no diffusion. Pure CNN-based optimization.



## How it works

A pretrained **VGG19** network is used as a fixed feature extractor. The algorithm holds both the content image and the style image through the network and captures:

- **Content** — deep feature activations at `conv_4` (what's in the image)
- **Style** — Gram matrices computed across `conv_1` through `conv_5` (texture and pattern, across scales)

Rather than training a model, it **optimizes the output image directly** — starting from your photo and nudging every pixel via backpropagation until it minimizes both the content loss and the style loss simultaneously. The optimizer is L-BFGS, which converges much faster than Adam for this task.

```
Content image ──► VGG19 ──► content features (conv_4)
                                                         ──► total loss ──► backprop into pixels
Style image   ──► VGG19 ──► Gram matrices (conv_1..5)
```

---

## Built with

- **PyTorch** — VGG19 feature extraction, L-BFGS optimization
- **Streamlit** — web UI, progress bar, file upload, download
- **Pillow** — image loading and format conversion

---

## Setup

```bash
git clone https://github.com/your-username/style-transfer-app.git
cd style-transfer-app

pip install -r requirements.txt

# Download the style images (Starry Night, The Scream, etc.)
python setup.py
```

Then run the app:

```bash
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

---

## Usage

1. **Upload your photo** — JPG or PNG, any size (resized to 512×512 internally)
2. **Pick a style** — Starry Night, The Scream, Kandinsky, Great Wave, or Mosaic
3. **Adjust settings** (optional) — optimization steps (50–500) and style strength
4. **Click "Stylize my photo"** — watch the progress bar, then download the result

GPU is used automatically if available. CPU works too — expect ~5–10 min per image.

---


## Configuration

| Setting | Default | Range | Effect |
|---|---|---|---|
| Optimization steps | 300 | 50–500 | More steps = more stylized, slower |
| Style weight | 1,000,000 | 10K–5M | Higher = painting texture dominates |

Content weight is fixed at 1. Style weight is the effective dial between "looks like your photo" and "looks like the painting."

---

