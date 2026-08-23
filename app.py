import pymongo
import json
import numpy as np
from flask import Flask, request, jsonify, render_template_string, session
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash
import tensorflow as tf
from PIL import Image, ImageOps
from datetime import datetime

app = Flask(__name__)
CORS(app)

app.secret_key = "PlantAI_Secure_Super_Secret_Key_123!"

# --- MONGODB CONFIGURATION ---
try:
    mongo_client = pymongo.MongoClient("mongodb local host connection")
    db = mongo_client["PlantAI_Database"]
    feedback_collection = db["User_Feedback"]
    users_collection = db["Users"] 
    history_collection = db["User_History"]
    print("STATUS: Connected to MongoDB Compass")
except Exception as e:
    print(f"Database Error: {e}")

# --- AI LOGIC ---
try:
    model = tf.keras.models.load_model('plant_disease_model.keras')
    with open('class_names.json', 'r') as f:
        class_names = json.load(f)
except Exception:
    class_names = ["System Offline"]

TREATMENT_PROTOCOLS = {
    "Apple___Apple_scab": "Apply sulfur or copper-based fungicides. Rake and destroy fallen leaves to prevent the disease from surviving the winter.",
    "Apple___Black_rot": "Prune out dead wood and dark spots. Remove dried, infected fruit from the tree. Apply protective sprays during the bloom period.",
    "Apple___Cedar_apple_rust": "Remove nearby Juniper bushes if possible. Apply protective sprays when apple buds begin to open.",
    "Apple___healthy": "Your plant looks completely healthy! Just keep watering it regularly and watch out for seasonal bugs.",
    "Blueberry___healthy": "Your plant is healthy. Make sure the soil stays slightly acidic (pH 4.5 to 5.5) for the best growth.",
    "Cherry_(including_sour)___Powdery_mildew": "Trim branches to let more air flow through. Spray neem oil or a safe fungicide if you see white powder on the leaves.",
    "Cherry_(including_sour)___healthy": "No disease detected. Keep trimming the branches to let sunlight reach the inner leaves.",
    "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot": "Avoid planting corn in the same spot every year. Clean up dead leaves and debris from the soil.",
    "Corn_(maize)___Common_rust_": "Usually doesn't need treatment. If it spreads a lot, use a standard plant fungicide from your local garden center.",
    "Corn_(maize)___Northern_Leaf_Blight": "Next season, try planting disease-resistant corn. Rotate crops and turn the soil to break the disease cycle.",
    "Corn_(maize)___healthy": "The leaves look strong and healthy. Just make sure the plant is getting enough fertilizer.",
    "Grape___Black_rot": "Trim away and throw out infected vines. Apply a plant-safe fungicide right when buds start to appear.",
    "Grape___Esca_(Black_Measles)": "There is no chemical cure. Protect cut branches with a sealant and remove heavily infected vines.",
    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)": "Remove infected leaves. Apply a preventative fungicide, especially during rainy seasons.",
    "Grape___healthy": "Your vines look great. Make sure they have a strong trellis to climb on.",
    "Orange___Haunglongbing_(Citrus_greening)": "CRITICAL: This disease is spread by tiny insects called psyllids. There is no cure; the tree must be removed to protect others.",
    "Peach___Bacterial_spot": "Avoid fertilizers with too much nitrogen. Apply a copper-based garden spray during the winter.",
    "Peach___healthy": "Your tree is perfectly healthy. Keep an eye out for small bugs near the bottom of the trunk.",
    "Pepper,_bell___Bacterial_spot": "Make sure you buy disease-free seeds. Water the soil directly instead of pouring water over the leaves.",
    "Pepper,_bell___healthy": "Healthy growth detected! Give it steady calcium to prevent the bottoms of the peppers from rotting.",
    "Potato___Early_blight": "Apply a standard vegetable fungicide. Try not to plant potatoes or tomatoes in the exact same spot next year.",
    "Potato___Late_blight": "HIGH ALERT: Destroy all infected plants immediately to stop it from spreading. Apply specialized late-blight treatments.",
    "Potato___healthy": "The leaves and stems look perfectly healthy. Keep an eye out for potato beetles.",
    "Raspberry___healthy": "Your plant looks great. Keep the branches thinned out so wind can blow through them easily.",
    "Soybean___healthy": "Healthy plant detected. Check the undersides of the leaves occasionally for tiny aphids.",
    "Squash___Powdery_mildew": "Spray with a mix of 40% milk and 60% water, or use a sulfur spray. Try planting resistant seeds next year.",
    "Strawberry___Leaf_scorch": "Pluck off the older, sick leaves. Make sure the soil drains well so it isn't sitting in mud.",
    "Strawberry___healthy": "Healthy growth! Put some straw on the ground so the berries don't sit directly in the dirt.",
    "Tomato___Bacterial_spot": "Remove infected plants. Avoid touching healthy plants when they are wet to stop the spread. Use a copper-based spray.",
    "Tomato___Early_blight": "Trim the bottom leaves so dirt doesn't splash onto them when it rains. Put mulch around the base.",
    "Tomato___Late_blight": "This is very aggressive. Pull out the infected plant immediately and throw it away at the end of the season.",
    "Tomato___Leaf_Mold": "If growing inside, open windows or use a fan. Try to keep the leaves dry when you water the plant.",
    "Tomato___Septoria_leaf_spot": "Use a copper fungicide. Pluck off the sick bottom leaves and try to keep the rest of the plant dry.",
    "Tomato___Spider_mites Two-spotted_spider_mite": "Spray the plant with a little water or neem oil to clear out heavy bug infestations.",
    "Tomato___Target_Spot": "Make sure the plant gets enough air flowing around it. Water the soil, not the leaves.",
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": "Use yellow sticky traps to catch the whiteflies spreading this. Remove infected plants right away.",
    "Tomato___Tomato_mosaic_virus": "There is no cure. Wash your hands and gardening tools often to stop it from spreading to other plants.",
    "Tomato___healthy": "Excellent, healthy plant. Keep the watering steady so your tomatoes don't crack as they grow."
}

def predict_disease(image):
    # FIXED: Replaced raw resizing with center-cropping to maintain original proportions and isolate target leaves
    img = ImageOps.fit(image, (224, 224), Image.Resampling.LANCZOS)
    img_array = np.array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    
    predictions = model.predict(img_array)[0]
    top_idx = np.argmax(predictions)
    confidence = float(predictions[top_idx] * 100)
    
    # FIXED: Added a contextual classification filter for out-of-bounds structural profiles
    if confidence < 75.0:
        return {
            "disease": "Unrecognized Specimen",
            "confidence": confidence,
            "advice": "The scanner cannot verify this asset with high confidence. Please align the camera closer and frame a clear plant leaf within the view screen."
        }
    
    class_name = class_names[top_idx]
    advice = TREATMENT_PROTOCOLS.get(class_name, "Pathogen identified. Isolate specimen and apply standard care.")
    
    return {
        "disease": class_name.replace('_', ' '), 
        "confidence": confidence,
        "advice": advice
    }

# --- FRONTEND DESIGN ---
HTML_MASTER = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>PlantAI | Elite Plant Protection</title>
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css" rel="stylesheet">
    <style>
        :root { 
            --bg-dark: #070e0a;
            --panel-bg: #0d1a12;
            --accent: #70e000; 
            --border-color: rgba(112, 224, 0, 0.4);
            --text-light: #f1f8f4;
            --text-gray: #a0aab2;
            --danger: #ff4757;
        }
        
        body {
            margin: 0; 
            font-family: 'Inter', -apple-system, sans-serif;
            background: linear-gradient(rgba(0,0,0,0.85), rgba(0,0,0,0.95)), 
                        url('https://images.unsplash.com/photo-1440615496174-ee7ecbe8e733?q=80&w=2000');
            background-size: cover; 
            background-attachment: fixed; 
            min-height: 100vh; 
            color: var(--text-light);
            font-size: 16px; 
            overflow-x: hidden;
        }

        header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 10px 5%;
            padding-top: calc(env(safe-area-inset-top) + 10px);
            background: rgba(7, 14, 10, 0.95);
            border-bottom: 1px solid var(--border-color);
            position: sticky;
            top: 0;
            z-index: 999;
            height: 50px;
        }
        .logo { 
            font-size: 24px; 
            font-weight: 900; 
            cursor: pointer; 
            color: var(--accent); 
            letter-spacing: -1px; 
        }
        .menu-trigger {
            font-size: 24px;
            color: var(--accent);
            cursor: pointer;
            background: none;
            border: none;
            padding: 5px;
        }

        .sidebar {
            height: 100%;
            width: 0;
            position: fixed;
            z-index: 1000;
            top: 0;
            left: 0;
            background-color: rgba(0, 0, 0, 0.95);
            border-right: 1px solid var(--border-color);
            overflow-x: hidden;
            transition: 0.3s ease;
            padding-top: 80px;
        }
        .sidebar a {
            padding: 15px 30px;
            text-decoration: none;
            font-size: 18px;
            color: var(--text-light);
            display: block;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 1px;
            cursor: pointer;
            transition: 0.2s;
        }
        .sidebar a:hover {
            color: var(--accent);
            background: rgba(112, 224, 0, 0.05);
        }
        .sidebar .close-btn {
            position: absolute;
            top: 15px;
            right: 25px;
            font-size: 30px;
            color: var(--danger);
            cursor: pointer;
        }
        .sidebar .user-badge-side {
            padding: 15px 30px;
            margin-bottom: 20px;
            border-bottom: 1px solid rgba(255,255,255,0.1);
            color: var(--accent);
            font-weight: 800;
        }

        .page { display: none; padding: 30px 5%; animation: fadeIn 0.4s ease-out; }
        .active { display: block; }
        @keyframes fadeIn { from { opacity: 0; transform: translateY(5px); } to { opacity: 1; transform: translateY(0); } }

        .hero-banner { text-align: center; max-width: 800px; margin: 20px auto 40px; }
        .hero-banner h1 { font-size: 42px; font-weight: 900; margin-bottom: 20px; line-height: 1.2; color: #fff;} 
        .hero-banner h1 span { color: var(--accent); }
        .hero-banner p { font-size: 18px; color: var(--text-gray); margin-bottom: 30px; line-height: 1.6; }

        .btn-elite { 
            background: var(--accent); 
            color: #000; 
            padding: 16px 32px; 
            border: none; 
            border-radius: 30px; 
            font-weight: 900; 
            cursor: pointer; 
            font-size: 16px; 
            text-transform: uppercase; 
            letter-spacing: 1px; 
            transition: 0.3s;
            width: 100%;
            box-sizing: border-box;
        }
        .btn-elite:hover { background: #fff; box-shadow: 0 0 15px rgba(112, 224, 0, 0.4); }

        .responsive-grid { 
            display: grid; 
            grid-template-columns: 1fr; 
            gap: 20px; 
            margin-top: 30px;
        }
        @media (min-width: 768px) {
            .responsive-grid { grid-template-columns: repeat(3, 1fr); }
            .hero-banner h1 { font-size: 64px; }
            .btn-elite { width: auto; }
            .dashboard-flex { display: flex; gap: 30px; justify-content: center; max-width: 1200px; margin: auto; }
            .dashboard-flex .panel-flex { flex: 1; }
        }

        .card { background: var(--panel-bg); padding: 25px; border-radius: 15px; border: 1px solid var(--border-color); }
        .card-header { display: flex; align-items: center; gap: 15px; margin-bottom: 15px; }
        .card-header i { font-size: 24px; color: var(--accent); }
        .card-header h3 { font-size: 20px; margin: 0; color: #fff; font-weight: 800;} 
        .card p { font-size: 15px; color: var(--text-gray); line-height: 1.6; margin: 0; } 

        .step-box { background: var(--panel-bg); border-radius: 15px; padding: 35px 20px; text-align: center; border: 1px solid var(--border-color); position: relative; margin-top: 25px;}
        .step-num { 
            position: absolute; top: -20px; left: 50%; transform: translateX(-50%);
            background: var(--accent); color: #000; width: 40px; height: 40px; border-radius: 50%;
            display: flex; align-items: center; justify-content: center; font-weight: 900; font-size: 18px;
        }
        .step-box i { font-size: 36px; color: #fff; margin-bottom: 15px; } 
        .step-box h4 { font-size: 20px; margin: 0 0 10px 0; color: var(--accent); } 
        .step-box p { font-size: 15px; color: var(--text-gray); line-height: 1.5; margin: 0;} 

        .panel-flex { 
            background: var(--panel-bg); border-radius: 20px; padding: 30px; 
            border: 1px solid var(--border-color); margin-bottom: 25px; display: flex; flex-direction: column;
        }
        .panel-flex h2 { margin: 0 0 20px 0; font-size: 28px; font-weight: 800; color: #fff; }
        .panel-flex h2.green-title { color: var(--accent); }

        .scanner-zone {
            border: 3px dashed rgba(112, 224, 0, 0.3); border-radius: 15px; 
            display: flex; flex-direction: column; align-items: center; justify-content: center;
            cursor: pointer; transition: 0.3s; margin-bottom: 20px; padding: 30px 20px; text-align: center;
            min-height: 180px;
        }
        .scanner-zone:hover { border-color: var(--accent); background: rgba(112, 224, 0, 0.05); }
        .scanner-zone i { font-size: 40px; color: var(--accent); margin-bottom: 15px; } 
        .scanner-zone p { margin: 0; color: #fff; font-size: 14px; font-weight: 700; text-transform: uppercase; letter-spacing: 1px; } 
        
        #preview { width: 100%; border-radius: 10px; display: none; object-fit: contain; max-height: 250px; margin-bottom: 5px;}

        .wait-state { padding: 40px 0; text-align: center; color: var(--text-gray); font-size: 15px; font-weight: 700; text-transform: uppercase; letter-spacing: 2px; opacity: 0.6;}
        
        .res-box { margin-bottom: 20px; }
        .res-tag { font-size: 13px; color: var(--text-gray); font-weight: 700; text-transform: uppercase; letter-spacing: 1px; display: block; margin-bottom: 5px; } 
        .res-main { font-size: 28px; font-weight: 900; color: #fff; word-wrap: break-word; } 
        .advice-box { color: var(--text-gray); line-height: 1.6; font-size: 16px; border-top: 1px solid rgba(255,255,255,0.1); padding-top: 15px; margin-top: 15px;} 

        .form-group { margin-bottom: 20px; }
        .form-group label { display: block; margin-bottom: 8px; font-weight: 700; color: var(--accent); font-size: 14px; text-transform: uppercase; } 
        .form-input { 
            width: 100%; box-sizing: border-box; background: rgba(255,255,255,0.05); border: 1px solid rgba(255,255,255,0.1); 
            padding: 15px; border-radius: 10px; color: white; font-size: 16px; outline: none; font-family: inherit; 
        }
        .form-input:focus { border-color: var(--accent); }
        .toggle-text { cursor:pointer; text-align:center; margin-top:20px; color:var(--text-gray); font-size: 15px; } 
        .toggle-text:hover { color: var(--accent); }

        .history-card {
            background: rgba(255,255,255,0.03); border-left: 4px solid var(--accent);
            padding: 20px; border-radius: 12px; margin-bottom: 15px;
        }
        .history-date { font-size: 13px; color: var(--text-gray); margin-bottom: 5px; font-weight: bold;}
        .history-title { font-size: 20px; font-weight: 900; color: #fff; margin-bottom: 5px; }
        .history-conf { font-size: 15px; color: var(--accent); margin-bottom: 10px; font-weight: bold;}
        .history-advice { font-size: 15px; color: var(--text-gray); line-height: 1.5;}
    </style>
</head>
<body>

    <header>
        <button class="menu-trigger" onclick="toggleNav()"><i class="fas fa-bars"></i></button>
        <div class="logo" onclick="go('home')">PLANTAI.</div>
        <div style="width: 24px;"></div> 
    </header>

    <div id="mySidebar" class="sidebar">
        <span class="close-btn" onclick="toggleNav()">&times;</span>
        {% if 'user_email' in session %}
            <div class="user-badge-side">
                <i class="fas fa-user-astronaut"></i> {{ session.get('user_name') }}
            </div>
        {% endif %}
        <a onclick="go('home')">Mission</a>
        <a onclick="go('about')">Strategy</a>
        <a onclick="go('detect')">Diagnosis</a>
        {% if 'user_email' in session %}
            <a onclick="go('history')">History</a>
        {% endif %}
        <a onclick="go('feedback')">Feedback</a>
        {% if 'user_email' in session %}
            <a onclick="logout()" style="color: var(--danger); margin-top: 30px;"><i class="fas fa-sign-out-alt"></i> LOGOUT</a>
        {% else %}
            <a onclick="go('auth')" style="color: var(--accent); margin-top: 30px;"><i class="fas fa-fingerprint"></i> PORTAL ACCESS</a>
        {% endif %}
    </div>

    <div id="auth" class="page">
        <div class="panel-flex" style="max-width: 500px; margin: auto;">
            <div id="login-view">
                <h2 style="text-align: center;">System Access</h2>
                <div class="form-group">
                    <label>Commander Email</label>
                    <input type="email" id="log-email" class="form-input" placeholder="enter email...">
                </div>
                <div class="form-group">
                    <label>Encrypted Key</label>
                    <input type="password" id="log-pass" class="form-input" placeholder="••••••••">
                </div>
                <button class="btn-elite" onclick="submitLogin()">AUTHENTICATE</button>
                <p id="log-status" style="text-align:center; color:var(--danger); font-weight:bold; margin-top:15px;"></p>
                <p class="toggle-text" onclick="toggleAuthView()">No clearance? Initialize account here.</p>
            </div>

            <div id="signup-view" style="display: none;">
                <h2 style="text-align: center;">Initialize Clearance</h2>
                <div class="form-group">
                    <label>Full Name</label>
                    <input type="text" id="reg-name" class="form-input" placeholder="enter name...">
                </div>
                <div class="form-group">
                    <label>Commander Email</label>
                    <input type="email" id="reg-email" class="form-input" placeholder="enter email...">
                </div>
                <div class="form-group">
                    <label>Encrypted Key</label>
                    <input type="password" id="reg-pass" class="form-input" placeholder="••••••••">
                </div>
                <button class="btn-elite" onclick="submitSignup()">ESTABLISH IDENTITY</button>
                <p id="reg-status" style="text-align:center; color:var(--danger); font-weight:bold; margin-top:15px;"></p>
                <p class="toggle-text" onclick="toggleAuthView()">Clearance exists? Return to login.</p>
            </div>
        </div>
    </div>

    <div id="home" class="page active">
        <div class="hero-banner">
            <h1>Don't Let Disease <span>Kill Your Plant.</span></h1>
            <p>Every second is a battle for biological survival. Use our frontier AI to decode the threat instantly and protect your plant's absolute life force.</p>
            <button class="btn-elite" onclick="go('detect')">ANALYZE MY PLANT <i class="fas fa-bolt" style="color: yellow; margin: 0 5px;"></i> ➔</button>
        </div>

        <div class="responsive-grid">
            <div class="card">
                <div class="card-header">
                    <i class="fas fa-microchip"></i>
                    <h3>Refined Intelligence</h3>
                </div>
                <p>Symptoms on a leaf can be deceptive and easy to misinterpret. Our AI is trained on verified botanical data to recognize the subtle markers of infection.</p>
            </div>
            <div class="card">
                <div class="card-header">
                    <i class="fas fa-shield-halved"></i>
                    <h3>Crop Security</h3>
                </div>
                <p>Identify blight, rust, and pests before they spread. Early detection is the difference between a total loss and a record harvest.</p>
            </div>
            <div class="card">
                <div class="card-header">
                    <i class="fas fa-vial-circle-check"></i>
                    <h3>Expert Solutions</h3>
                </div>
                <p>We don't just name the disease. We provide a tailored tactical plan to treat your soil and protect the healthy life cycles of your environment.</p>
            </div>
        </div>
    </div>

    <div id="about" class="page">
        <div style="text-align: center; margin-bottom: 20px;">
            <h2 style="font-size: 36px; margin: 0; color: #fff;">How PlantAI Works</h2>
            <p style="font-size: 18px; color: var(--text-gray); margin-top: 10px;">Three simple steps to a healthier garden.</p>
        </div>
        
        <div class="responsive-grid" style="max-width: 1000px; margin-left: auto; margin-right: auto;">
            <div class="step-box">
                <div class="step-num">1</div>
                <i class="fas fa-mobile-screen"></i>
                <h4>Take a Photo</h4>
                <p>Get close to the sick leaf. Make sure the lighting is good and the image is clear.</p>
            </div>
            <div class="step-box">
                <div class="step-num">2</div>
                <i class="fas fa-microchip"></i>
                <h4>AI Scans It</h4>
                <p>Our intelligent system matches your photo against thousands of known plant diseases.</p>
            </div>
            <div class="step-box">
                <div class="step-num">3</div>
                <i class="fas fa-heart-pulse"></i>
                <h4>Get the Cure</h4>
                <p>Follow our simple, step-by-step instructions to treat the plant and bring it back to life.</p>
            </div>
        </div>
    </div>

    <div id="detect" class="page">
        {% if 'user_email' not in session %}
        <div class="panel-flex" style="max-width: 600px; margin: auto; text-align: center;">
            <i class="fas fa-lock" style="font-size:50px; color:var(--accent); margin-bottom:20px;"></i>
            <h2 style="margin-bottom: 10px;">Access Denied</h2>
            <p style="color: var(--text-gray); font-size: 18px; margin-bottom:30px;">Authentication required to initialize neural scanners.</p>
            <button class="btn-elite" onclick="go('auth')">LOGIN PORTAL</button>
        </div>
        {% else %}
        <div class="dashboard-flex">
            <div class="panel-flex">
                <h2>Pathogen Scanner</h2>
                <div class="scanner-zone" onclick="document.getElementById('leaf-input').click()">
                    <div id="upload-placeholder">
                        <i class="fas fa-expand"></i>
                        <p>INITIALIZE SPECIMEN UPLOAD</p>
                    </div>
                    <img id="preview">
                </div>
                <input type="file" id="leaf-input" hidden accept="image/*" capture="environment">
                <button id="detect-btn" class="btn-elite" disabled style="width: 100%;">EXECUTE NEURAL SCAN</button>
            </div>

            <div class="panel-flex">
                <h2 class="green-title">AI Diagnostics</h2>
                
                <div id="result-content" style="display: none;">
                    <div class="res-box">
                        <span class="res-tag">Detected Pathology</span>
                        <div id="res-disease" class="res-main">-</div>
                    </div>
                    <div class="res-box">
                        <span class="res-tag">Confidence Index</span>
                        <div id="res-conf" class="res-main" style="color: var(--accent);">0%</div>
                    </div>
                    <div class="advice-box">
                        <strong style="color: #fff;">Tactical Protocol:</strong> <span id="res-advice"></span>
                    </div>
                </div>

                <div id="wait-state" class="wait-state">AWAITING NEURAL INPUT</div>
            </div>
        </div>
        {% endif %}
    </div>

    <div id="history" class="page">
        <div class="panel-flex" style="max-width: 800px; margin: auto;">
            <h2 style="margin-bottom: 30px;">Scan History</h2>
            <div id="history-container"></div>
        </div>
    </div>

    <div id="feedback" class="page">
        <div class="panel-flex" style="max-width: 600px; margin: auto;">
            <h2 style="margin-bottom: 10px;">Submit Intelligence</h2>
            <p style="color: var(--text-gray); font-size: 16px; margin-bottom: 25px;">Transmit your findings to the core system.</p>
            
            <div class="form-group">
                <label>User Identity</label>
                <input type="text" id="fb-name" class="form-input" value="{{ session.get('user_name', '') }}">
            </div>
            <div class="form-group">
                <label>Neural Feedback</label>
                <textarea id="fb-message" class="form-input" rows="5"></textarea>
            </div>
            <button class="btn-elite" onclick="submitFeedback()">TRANSMIT TO CORE</button>
            <p id="fb-status" style="margin-top:20px; text-align:center; font-weight:bold; color:var(--accent)"></p>
        </div>
    </div>

    <script>
        function toggleNav() {
            const side = document.getElementById("mySidebar");
            if (side.style.width === "280px") {
                side.style.width = "0";
            } else {
                side.style.width = "280px";
            }
        }

        function go(id) {
            document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
            const targetPage = document.getElementById(id);
            if(targetPage) {
                targetPage.classList.add('active');
            }
            document.getElementById("mySidebar").style.width = "0";
            window.scrollTo(0,0);
            
            if(id === 'history') {
                loadHistory();
            }
        }

        let isLoginView = true;
        function toggleAuthView() {
            isLoginView = !isLoginView;
            document.getElementById('login-view').style.display = isLoginView ? 'block' : 'none';
            document.getElementById('signup-view').style.display = isLoginView ? 'none' : 'block';
            document.getElementById('log-status').innerText = "";
            document.getElementById('reg-status').innerText = "";
        }

        async function submitSignup() {
            const name = document.getElementById('reg-name').value;
            const email = document.getElementById('reg-email').value;
            const password = document.getElementById('reg-pass').value;
            if(!name || !email || !password) return document.getElementById('reg-status').innerText = "Provide all inputs.";
            
            const res = await fetch('/api/signup', { method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({name, email, password}) });
            const data = await res.json();
            if(data.success) window.location.reload(); else document.getElementById('reg-status').innerText = data.error;
        }

        async function submitLogin() {
            const email = document.getElementById('log-email').value;
            const password = document.getElementById('log-pass').value;
            if(!email || !password) return document.getElementById('log-status').innerText = "Provide all inputs.";
            
            const res = await fetch('/api/login', { method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({email, password}) });
            const data = await res.json();
            if(data.success) window.location.reload(); else document.getElementById('log-status').innerText = data.error;
        }

        async function logout() { await fetch('/api/logout'); window.location.reload(); }

        const input = document.getElementById('leaf-input');
        const preview = document.getElementById('preview');
        const placeholder = document.getElementById('upload-placeholder');
        const btn = document.getElementById('detect-btn');

        if(input) {
            input.onchange = () => {
                const [file] = input.files;
                if (file) {
                    preview.src = URL.createObjectURL(file);
                    preview.style.display = 'block';
                    placeholder.style.display = 'none';
                    btn.disabled = false;
                }
            };

            btn.onclick = async () => {
                const fd = new FormData(); fd.append('file', input.files[0]);
                btn.innerHTML = 'ANALYZING...';
                try {
                    const response = await fetch('/predict', { method: 'POST', body: fd });
                    if(response.status === 401) { alert("Session expired."); return logout(); }
                    const data = await response.json();
                    
                    if (data.success) {
                        document.getElementById('wait-state').style.display = 'none';
                        document.getElementById('result-content').style.display = 'block';
                        const res = data.predictions[0];
                        document.getElementById('res-disease').innerText = res.disease;
                        document.getElementById('res-conf').innerText = res.confidence.toFixed(1) + '%';
                        document.getElementById('res-advice').innerText = res.advice;
                    }
                } catch (e) { alert("Core Link Failed."); }
                finally { btn.innerHTML = "EXECUTE NEURAL SCAN"; }
            };
        }

        async function loadHistory() {
            const container = document.getElementById('history-container');
            container.innerHTML = '<div style="text-align:center; color:var(--text-gray);">Retrieving records...</div>';
            
            try {
                const res = await fetch('/api/history');
                const data = await res.json();
                
                if(data.success) {
                    if(data.history.length === 0) {
                        container.innerHTML = '<div style="text-align:center; color:var(--text-gray); font-size: 18px;">No scan history found on record.</div>';
                        return;
                    }
                    
                    let html = '';
                    data.history.forEach(item => {
                        html += `
                            <div class="history-card">
                                <div class="history-date"><i class="fas fa-clock"></i> ${item.timestamp}</div>
                                <div class="history-title">${item.disease}</div>
                                <div class="history-conf">Confidence Match: ${item.confidence.toFixed(1)}%</div>
                                <div class="history-advice"><strong>Protocol:</strong> ${item.advice}</div>
                            </div>
                        `;
                    });
                    container.innerHTML = html;
                }
            } catch(e) {
                container.innerHTML = '<div style="text-align:center; color:red;">Failed to retrieve core database records.</div>';
            }
        }

        async function submitFeedback() {
            const name = document.getElementById('fb-name').value;
            const msg = document.getElementById('fb-message').value;
            if(!name || !msg) return;
            try {
                const res = await fetch('/feedback', { method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({name, message: msg}) });
                const data = await res.json();
                if(data.success) {
                    document.getElementById('fb-status').innerText = "Intelligence Transmitted.";
                    document.getElementById('fb-message').value = '';
                }
            } catch(e) {}
        }
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_MASTER)

# --- API ROUTES ---
@app.route('/api/signup', methods=['POST'])
def signup():
    data = request.json
    if users_collection.find_one({"email": data['email']}):
        return jsonify({'success': False, 'error': 'Email is already registered.'})
    
    hashed_password = generate_password_hash(data['password'])
    users_collection.insert_one({
        "name": data['name'],
        "email": data['email'],
        "password": hashed_password
    })
    
    session['user_email'] = data['email']
    session['user_name'] = data['name']
    return jsonify({'success': True})

@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    user = users_collection.find_one({"email": data['email']})
    
    if user and check_password_hash(user['password'], data['password']):
        session['user_email'] = user['email']
        session['user_name'] = user['name']
        return jsonify({'success': True})
    else:
        return jsonify({'success': False, 'error': 'Invalid credentials.'})

@app.route('/api/logout', methods=['GET'])
def logout():
    session.clear()
    return jsonify({'success': True})

@app.route('/api/history', methods=['GET'])
def get_history():
    if 'user_email' not in session:
        return jsonify({'success': False, 'error': 'Unauthorized'}), 401
    
    records = list(history_collection.find(
        {"user_email": session['user_email']}, 
        {'_id': 0}
    ).sort("timestamp", -1))
    
    return jsonify({'success': True, 'history': records})

@app.route('/predict', methods=['POST'])
def predict():
    if 'user_email' not in session:
        return jsonify({'error': 'Unauthorized access'}), 401
        
    if 'file' not in request.files: 
        return jsonify({'error': 'No file'})
    
    file = request.files['file']
    img = Image.open(file).convert('RGB')
    
    prediction_data = predict_disease(img)
    
    history_collection.insert_one({
        "user_email": session['user_email'],
        "disease": prediction_data['disease'],
        "confidence": prediction_data['confidence'],
        "advice": prediction_data['advice'],
        "timestamp": datetime.now().strftime("%Y-%m-%d %I:%M %p")
    })
    
    return jsonify({'success': True, 'predictions': [prediction_data]})

@app.route('/feedback', methods=['POST'])
def feedback():
    data = request.json
    try:
        feedback_collection.insert_one({
            "name": data['name'],
            "message": data['message']
        })
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
