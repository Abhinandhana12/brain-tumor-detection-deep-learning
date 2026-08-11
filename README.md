# NEURO·SCAN — Brain Tumor Detection Web App

A complete, working web app for MRI-based brain tumor detection: a CNN trained
from scratch on your dataset, served through a Flask backend, with a custom
"diagnostic console" frontend.

## What's inside

```
brain_tumor_app/
├── app.py                     Flask backend (serves the page + /predict API)
├── train_model.py              Training script (already run for you once)
├── requirements.txt
├── dataset/
│   └── brain_tumor_dataset/
│       ├── yes/                155 tumor MRI images
│       └── no/                 98 healthy MRI images
├── model/
│   └── brain_tumor_model.h5    Trained model (saved, ready to use)
├── templates/
│   └── index.html              Frontend page
├── static/
│   ├── css/style.css           Frontend styling
│   └── js/script.js            Frontend logic (upload, preview, predict)
└── uploads/                     (scratch folder, unused at runtime)
```

## 1. Install dependencies

```bash
cd brain_tumor_app
python3 -m venv venv
source venv/bin/activate        # on Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## 2. (Optional) Retrain the model

A trained model is already included at `model/brain_tumor_model.h5`, so you
can skip straight to step 3. If you want to retrain later (e.g. after adding
more images to `dataset/brain_tumor_dataset/yes` or `/no`):

```bash
python train_model.py
```

This prints the final validation accuracy and confusion matrix, then
overwrites `model/brain_tumor_model.h5`.

**About the model:** it's a compact 3-block CNN trained from scratch (no
internet access to pretrained ImageNet weights was available while building
this). With only 253 total images it reaches **~79% validation accuracy** —
a realistic, honestly-reported number for a dataset this size. If you want
higher accuracy for your final submission, the easiest levers are:
- Add more images to `dataset/brain_tumor_dataset/yes` and `/no`
- Swap in transfer learning (MobileNetV2 / VGG16 with `weights="imagenet"`)
  once you have internet access to download pretrained weights
- Run k-fold cross-validation to get a more stable accuracy estimate

## 3. Run the app

```bash
python app.py
```

Then open **http://127.0.0.1:5000** in your browser.

## 4. Use it

1. Drop an MRI image (JPG/PNG/BMP) into the scan frame, or click to browse.
2. Click **Run Analysis**.
3. The right panel shows the verdict (tumor / no tumor), a confidence score,
   and a probability breakdown for both classes.

## Notes for your project report / demo

- Architecture: 3 convolutional blocks (8→16→32 filters) → global average
  pooling → dense(32) → dropout(0.5) → sigmoid output. Kept deliberately
  small to avoid overfitting on 253 images.
- Loss: binary cross-entropy. Optimizer: Adam. Regularization: L2 weight
  decay + dropout + data augmentation (rotation, shift, zoom, flip).
- Input size: 96×96 RGB, normalized to [0, 1].
- Confusion matrix on the held-out validation split (38 images):
  TP 20, TN 10, FP 5, FN 3 → ~79% accuracy.
- This is a decision-support demo, not a certified diagnostic tool — the
  UI states this explicitly, which is worth keeping in any presentation.
