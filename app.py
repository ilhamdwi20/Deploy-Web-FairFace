from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
import os
from werkzeug.utils import secure_filename
import numpy as np
from PIL import Image
from model_loader import load_fairface_model, RACE_LABELS, GENDER_LABELS, AGE_LABELS
import tensorflow as tf
import base64
import io

app = Flask(__name__)
app.secret_key = 'super_secret_key_for_fairface_demo' # Replace with a secure key in production
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg'}

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Load Model
MODEL_PATH = 'models/fairface_cnn_optimized.h5'
print(f"Loading model from {MODEL_PATH}...")
try:
    model = load_fairface_model(MODEL_PATH)
    print("Model loaded successfully!")
except Exception as e:
    print(f"FAILED to load model: {e}")
    model = None

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

def preprocess_image(image_input):
    """Preprocess image from path or file-like object."""
    if isinstance(image_input, str) and os.path.exists(image_input):
        img = Image.open(image_input).convert('RGB')
    else:
        img = Image.open(image_input).convert('RGB')
    
    img = img.resize((224, 224))
    img_array = np.array(img)
    img_array = img_array / 255.0  # Normalize to [0, 1]
    img_array = np.expand_dims(img_array, axis=0) # Add batch dimension
    return img_array

@app.route('/')
def index():
    if 'user' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        # Mock Authentication
        if username == 'admin' and password == 'admin':
            session['user'] = username
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid credentials! Try admin/admin.', 'danger')
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect(url_for('login'))
    # Use the new premium template
    return render_template('tampilan.html', user=session['user'])

@app.route('/detect', methods=['GET', 'POST'])
def detect():
    if 'user' not in session:
        return jsonify({'status': 'error', 'message': 'Unauthorized'}), 401
    
    if request.method == 'POST':
        file = None
        if 'file' in request.files:
            file = request.files['file']
        elif request.is_json and 'image' in request.get_json():
            # Handle base64 image if sent via JSON
            image_data = request.get_json()['image']
            if ',' in image_data:
                image_data = image_data.split(',')[1]
            file = io.BytesIO(base64.b64decode(image_data))
        
        if not file:
            return jsonify({'status': 'error', 'message': 'No image provided'}), 400

        if model:
            try:
                # Save file if it has a filename (real file upload)
                if hasattr(file, 'filename') and file.filename != '' and allowed_file(file.filename):
                    filename = secure_filename(file.filename)
                    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                    file.save(filepath)
                    img = preprocess_image(filepath)
                    image_url = url_for('static', filename=f'uploads/{filename}')
                else:
                    # In-memory file (base64)
                    img = preprocess_image(file)
                    image_url = None

                # Predict
                predictions = model.predict(img)
                
                # Unpack based on output order: [race, gender, age]
                race_pred = predictions[0][0]
                gender_pred = predictions[1][0]
                age_pred = predictions[2][0]
                
                race_idx = np.argmax(race_pred)
                gender_idx = np.argmax(gender_pred)
                age_idx = np.argmax(age_pred)
                
                # FairFace ages are usually mapped to buckets
                # For age, we can return the bucket string or a mid-point
                age_str = AGE_LABELS.get(age_idx, 'Unknown')
                
                result = {
                    'status': 'complete',
                    'race': RACE_LABELS.get(race_idx, 'Unknown'),
                    'gender': GENDER_LABELS.get(gender_idx, 'Unknown'),
                    'age': age_str,
                    'race_confidence': round(float(race_pred[race_idx]) * 100, 2),
                    'gender_confidence': round(float(gender_pred[gender_idx]) * 100, 2),
                    'age_confidence': round(float(age_pred[age_idx]) * 100, 2),
                    'image_url': image_url
                }
                return jsonify(result)
            except Exception as e:
                return jsonify({'status': 'error', 'message': str(e)}), 500
        else:
            return jsonify({'status': 'error', 'message': 'Model not loaded'}), 503
                
    return render_template('detect.html', result=None)

@app.route('/set_language/<lang>')
def set_language(lang):
    if lang in ['en', 'id']:
        session['lang'] = lang
    return redirect(request.referrer or url_for('index'))

from messages import translations

@app.context_processor
def inject_conf_var():
    lang = session.get('lang', 'en')
    return dict(lang=lang, translations=translations)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
