"""
Brain Tumor Detection - Model Training Script
------------------------------------------------
Trains a compact CNN from scratch on MRI images
(dataset/brain_tumor_dataset/yes, dataset/brain_tumor_dataset/no)
and saves the trained model to model/brain_tumor_model.h5

Note: this sandbox has no internet access to pretrained ImageNet weights,
so this is a deliberately small CNN (few filters, heavy regularization)
tuned for a 253-image dataset, where a large/deep network would simply
memorize the training images instead of generalizing.

Run:
    python train_model.py
"""

import os
import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models, regularizers
from sklearn.model_selection import train_test_split
from PIL import Image

DATA_DIR = os.path.join(os.path.dirname(__file__), "dataset", "brain_tumor_dataset")
IMG_SIZE = 96
MODEL_DIR = os.path.join(os.path.dirname(__file__), "model")
os.makedirs(MODEL_DIR, exist_ok=True)
SEED = 1
tf.random.set_seed(SEED)
np.random.seed(SEED)


def load_dataset():
    X, y = [], []
    for label, folder in enumerate(["no", "yes"]):  # no=0 (healthy), yes=1 (tumor)
        folder_path = os.path.join(DATA_DIR, folder)
        for fname in os.listdir(folder_path):
            fpath = os.path.join(folder_path, fname)
            try:
                img = Image.open(fpath).convert("RGB").resize((IMG_SIZE, IMG_SIZE))
                X.append(np.array(img, dtype=np.float32) / 255.0)
                y.append(label)
            except Exception as e:
                print(f"Skipping {fpath}: {e}")
    return np.array(X), np.array(y)


def build_model():
    reg = regularizers.l2(2e-4)
    model = models.Sequential([
        layers.Input(shape=(IMG_SIZE, IMG_SIZE, 3)),

        layers.Conv2D(8, (3, 3), activation="relu", padding="same", kernel_regularizer=reg),
        layers.MaxPooling2D(2, 2),

        layers.Conv2D(16, (3, 3), activation="relu", padding="same", kernel_regularizer=reg),
        layers.MaxPooling2D(2, 2),

        layers.Conv2D(32, (3, 3), activation="relu", padding="same", kernel_regularizer=reg),
        layers.MaxPooling2D(2, 2),

        layers.GlobalAveragePooling2D(),
        layers.Dense(32, activation="relu", kernel_regularizer=reg),
        layers.Dropout(0.5),
        layers.Dense(1, activation="sigmoid"),
    ])
    model.compile(optimizer=tf.keras.optimizers.Adam(learning_rate=1e-3),
                  loss="binary_crossentropy",
                  metrics=["accuracy"])
    return model


def main():
    print("Loading dataset...")
    X, y = load_dataset()
    print(f"Loaded {len(X)} images -> tumor: {int(y.sum())}, healthy: {int((1 - y).sum())}")

    X_train, X_val, y_train, y_val = train_test_split(
        X, y, test_size=0.15, random_state=SEED, stratify=y
    )
    print(f"Train: {len(X_train)}  Val: {len(X_val)}")

    datagen = tf.keras.preprocessing.image.ImageDataGenerator(
        rotation_range=15,
        width_shift_range=0.1,
        height_shift_range=0.1,
        zoom_range=0.1,
        horizontal_flip=True,
        fill_mode="nearest",
    )

    model = build_model()
    model.summary()

    callbacks = [
        tf.keras.callbacks.EarlyStopping(patience=12, restore_best_weights=True, monitor="val_loss"),
        tf.keras.callbacks.ReduceLROnPlateau(patience=5, factor=0.5, monitor="val_loss", min_lr=1e-6),
    ]

    model.fit(
        datagen.flow(X_train, y_train, batch_size=16, seed=SEED),
        validation_data=(X_val, y_val),
        epochs=60,
        callbacks=callbacks,
        verbose=2,
    )

    val_loss, val_acc = model.evaluate(X_val, y_val, verbose=0)
    print(f"\nFinal validation accuracy: {val_acc*100:.2f}%  (val loss: {val_loss:.4f})")

    preds = (model.predict(X_val, verbose=0) > 0.5).astype(int).flatten()
    tp = int(((preds == 1) & (y_val == 1)).sum())
    tn = int(((preds == 0) & (y_val == 0)).sum())
    fp = int(((preds == 1) & (y_val == 0)).sum())
    fn = int(((preds == 0) & (y_val == 1)).sum())
    print(f"Confusion matrix -> TP:{tp} TN:{tn} FP:{fp} FN:{fn}")

    model.save(os.path.join(MODEL_DIR, "brain_tumor_model.h5"))
    print(f"Model saved to {os.path.join(MODEL_DIR, 'brain_tumor_model.h5')}")


if __name__ == "__main__":
    main()
