import tensorflow as tf
import numpy as np
import os
from sklearn.model_selection import train_test_split
# Optional: import your own feature extractor module if available
# import feature_extractor

# --- Configuration (must match your main app) ---
OUTPUT_DIR = "models"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "emotionclassifierweights.h5")
NUM_EMOTIONS = 4  # tristesse, colère, peur, anxiété
INPUT_SIZE = 40  # Number of MFCC features

# --- Model Definition ---
def build_model(input_shape, num_classes):
    """Defines the sequential model architecture."""
    model = tf.keras.models.Sequential([
        tf.keras.layers.Dense(256, activation='relu', input_shape=input_shape),
        tf.keras.layers.Dropout(0.3),
        tf.keras.layers.Dense(128, activation='relu'),
        tf.keras.layers.Dropout(0.3),
        tf.keras.layers.Dense(64, activation='relu'),
        tf.keras.layers.Dense(num_classes, activation='softmax')
    ])
    return model

# --- Data Loading ---
def load_and_prepare_data():
    """
    Load your dataset, extract MFCC features, then create labels.
    Replace placeholder data with your real data loading and feature extraction.
    
    Returns:
        X: np.array, shape (N_samples, INPUT_SIZE)
        Y: np.array, one-hot labels, shape (N_samples, NUM_EMOTIONS)
    """
    print("⚠️ Replace this function with your dataset loading and feature extraction.")
    
    N_SAMPLES = 1000  # Number of samples placeholder
    
    # Generate random features as placeholder
    X = np.random.rand(N_SAMPLES, INPUT_SIZE).astype(np.float32)
    
    # Generate random integer labels for 4 classes
    Y_int = np.random.randint(0, NUM_EMOTIONS, size=N_SAMPLES)
    
    # Convert to one-hot
    Y = tf.keras.utils.to_categorical(Y_int, num_classes=NUM_EMOTIONS)
    
    return X, Y

# --- Main training script ---
if __name__ == "__main__":
    # Load data
    X, Y = load_and_prepare_data()
    
    # Split train/test
    X_train, X_test, Y_train, Y_test = train_test_split(
        X, Y, test_size=0.2, random_state=42
    )
    
    # Build model
    model = build_model(input_shape=(INPUT_SIZE,), num_classes=NUM_EMOTIONS)
    
    # Compile model
    model.compile(
        optimizer="adam",
        loss="categorical_crossentropy",
        metrics=["accuracy"]
    )
    
    model.summary()
    
    # Train model
    print("\nStarting model training...")
    history = model.fit(
        X_train, Y_train,
        epochs=50,     # Increase as needed
        batch_size=32,
        validation_data=(X_test, Y_test),
        verbose=1
    )
    
    # Evaluate model
    loss, accuracy = model.evaluate(X_test, Y_test, verbose=0)
    print(f"\nFinal Test Accuracy: {accuracy*100:.2f}%")
    
    # Ensure output directory exists
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
    
    # Save weights
    model.save_weights(OUTPUT_PATH)
    print(f"\n✅ Model weights saved at: {OUTPUT_PATH}")
