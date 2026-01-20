import tensorflow as tf

RACE_LABELS = {
    0: 'White',
    1: 'Black',
    2: 'Latino_Hispanic',
    3: 'East Asian',
    4: 'Southeast Asian',
    5: 'Indian',
    6: 'Middle Eastern'
}

GENDER_LABELS = {
    0: 'Male',
    1: 'Female'
}

AGE_LABELS = {
    0: '0-2',
    1: '3-9',
    2: '10-19',
    3: '20-29',
    4: '30-39',
    5: '40-49',
    6: '50-59',
    7: '60-69',
    8: 'more than 70'
}

def load_fairface_model(model_path):
    """Loads the FairFace model."""
    try:
        # Most FairFace models saved as .h5 can be loaded directly
        model = tf.keras.models.load_model(model_path)
        return model
    except Exception as e:
        print(f"Error loading model: {e}")
        raise e
