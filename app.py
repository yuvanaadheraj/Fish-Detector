import cv2
import io
import base64
import numpy as np
from flask import Flask, render_template, request, jsonify
from ultralytics import YOLO
from PIL import Image

app = Flask(__name__)
model = YOLO('fish_detector_model.pt')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/detect', methods=['POST'])
def detect():
    if 'image' not in request.files:
        return jsonify({'error': 'No image uploaded'}), 400

    file = request.files['image']
    img = Image.open(file.stream).convert('RGB')
    img_np = np.array(img)

    results = model.predict(source=img_np, conf=0.5, save=False)
    annotated = results[0].plot()  # BGR numpy array

    # Convert BGR -> RGB -> base64 PNG
    annotated_rgb = cv2.cvtColor(annotated, cv2.COLOR_BGR2RGB)
    pil_img = Image.fromarray(annotated_rgb)
    buf = io.BytesIO()
    pil_img.save(buf, format='PNG')
    buf.seek(0)
    img_b64 = base64.b64encode(buf.read()).decode('utf-8')

    return jsonify({'image': img_b64})

if __name__ == '__main__':
    app.run(debug=True)
