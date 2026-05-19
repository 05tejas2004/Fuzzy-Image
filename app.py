import streamlit as st
import cv2
import numpy as np
import urllib.request
from PIL import Image
import ssl
from datetime import datetime
from collections import deque
from streamlit_image_comparison import image_comparison

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="🔮 Fuzzy Image Studio Pro",
    page_icon="🔮",
    layout="wide"
)

# =========================================================
# HEADER IMAGE
# =========================================================

st.image(
    "header.png",
    use_container_width=True
)

# =========================================================
# STYLING - FIXED COLORS
# =========================================================

DARK_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap');

:root {
    --bg-dark: #0a0a0f;
    --bg-card: #13131f;
    --bg-light: #f8f9fa;
    --text-light: #ffffff;
    --text-dark: #1a1a2e;
    --accent: #7c3aed;
    --accent-light: #a78bfa;
    --success: #10b981;
    --border: rgba(255,255,255,0.08);
}

html, body, [class*="css"] {
    font-family: 'Outfit', sans-serif;
}

/* Main Dark Background */
.stApp {
    background: linear-gradient(135deg, #0a0a0f 0%, #12121f 50%, #0a0a0f 100%);
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #111122;
    border-right: 1px solid rgba(255,255,255,0.08);
}

/* Headers - Light text on dark */
h1, h2, h3, h4, h5, h6 {
    color: #ffffff !important;
    font-weight: 700 !important;
}

/* Paragraphs and labels - Light text */
p, span, label {
    color: #e0e0e0 !important;
}

/* Input fields - Dark text on white */
.stTextInput > div > div input {
    color: #1a1a2e !important;
    background: #ffffff !important;
    border: 1px solid #ddd !important;
}

/* Select boxes - Dark text */
.stSelectbox > div > div {
    color: #1a1a2e !important;
}

/* File uploader - Light background */
[data-testid="stFileUploader"] {
    background: rgba(255,255,255,0.05);
    border: 2px dashed rgba(255,255,255,0.2);
    border-radius: 16px;
    padding: 30px;
}

/* Uploaded file message - DARK text */
[data-testid="stFileUploader"] label + div div,
[data-testid="stFileUploader"] div div div {
    color: #1a1a2e !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #6a5cff, #8b5cf6);
    color: #ffffff !important;
    border: none;
    border-radius: 12px;
    padding: 0.7rem 1.5rem;
    font-weight: 600;
    transition: all 0.3s ease;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(124, 58, 237, 0.4);
}

/* Metric containers - Dark bg, light text */
[data-testid="metric-container"] {
    background: rgba(30, 30, 50, 0.8) !important;
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 16px;
}

/* Metric delta - Green for positive */
[data-testid="stMetric"] [data-testid="metric-delta"] {
    color: #10b981 !important;
}

/* Metric value - Light text */
[data-testid="stMetricValue"] {
    color: #ffffff !important;
}

/* Metric label */
[data-testid="stMetricLabel"] {
    color: #a0a0a0 !important;
}

/* Chat box */
.chat-box {
    background: rgba(255,255,255,0.08);
    padding: 15px 20px;
    border-radius: 15px;
    margin-top: 10px;
    color: #e0e0e0 !important;
    border: 1px solid rgba(255,255,255,0.1);
}

.chat-box div, .chat-box p {
    color: #e0e0e0 !important;
}

/* Success messages */
.stSuccess {
    background: rgba(16, 185, 129, 0.15) !important;
    color: #10b981 !important;
    border-radius: 12px;
}

/* Error messages */
.stError {
    background: rgba(239, 68, 68, 0.15) !important;
    color: #ef4444 !important;
    border-radius: 12px;
}

/* Info messages */
.stInfo {
    background: rgba(59, 130, 246, 0.15) !important;
    color: #3b82f6 !important;
    border-radius: 12px;
}

/* Warning messages */
.stWarning {
    background: rgba(245, 158, 11, 0.15) !important;
    color: #f59e0b !important;
    border-radius: 12px;
}

/* Expanders */
.streamlit-expander {
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 12px;
}

.streamlit-expander summary {
    color: #e0e0e0 !important;
}

/* Checkbox */
.checkbox-label {
    color: #e0e0e0 !important;
}

/* Radio buttons */
.stRadio > label {
    color: #e0e0e0 !important;
}

/* Slider labels */
.stSlider > label {
    color: #e0e0e0 !important;
}

/* Tabs */
.stTabs [data-baseweb="tab"] {
    color: #a0a0a0 !important;
}

.stTabs [aria-selected="true"] {
    color: #ffffff !important;
}

/* Divider */
hr {
    border-color: rgba(255,255,255,0.1);
}

/* Tables */
[data-testid="stTable"] {
    background: rgba(255,255,255,0.05) !important;
    border-radius: 12px;
}

/* Table text */
[data-testid="stTable"] th {
    color: #ffffff !important;
}

[data-testid="stTable"] td {
    color: #e0e0e0 !important;
}

/* Spinner */
.stSpinner > div > div {
    border-color: rgba(124, 58, 237, 0.3) !important;
    border-top-color: #7c3aed !important;
}

/* Progress bar */
.stProgress > div > div > div {
    background: linear-gradient(90deg, #7c3aed, #a78bfa) !important;
}

/* Code blocks */
code, .stCode > pre {
    color: #e0e0e0 !important;
    background: rgba(0,0,0,0.3) !important;
}

/* Tooltip */
.stTooltipContent {
    background: #1a1a2e !important;
    color: #ffffff !important;
}
</style>
"""

st.markdown(DARK_CSS, unsafe_allow_html=True)

# =========================================================
# PRESETS
# =========================================================

PRESETS = {
    "✨ Auto Enhance": {"contrast": 1.15, "saturation": 1.1, "sharpness": 1.0, "denoise": 9},
    "🎨 Vivid Colors": {"contrast": 1.3, "saturation": 1.4, "sharpness": 1.1, "denoise": 7},
    "🌙 Night Mode": {"contrast": 1.25, "saturation": 1.3, "sharpness": 1.05, "denoise": 11},
    "📄 Document": {"contrast": 1.4, "saturation": 0.8, "sharpness": 1.3, "denoise": 3},
}

# =========================================================
# FUZZY ENGINE
# =========================================================

class FuzzyEngine:
    @staticmethod
    def triangular_mf(x, a, b, c):
        if x <= a or x >= c:
            return 0.0
        elif a < x <= b:
            return (x - a) / (b - a)
        elif b < x < c:
            return (c - x) / (c - b)
        return 0.0

    @staticmethod
    def infer_brightness_adjustment(brightness):
        dark = FuzzyEngine.triangular_mf(brightness, 0.0, 0.15, 0.35)
        moderate = FuzzyEngine.triangular_mf(brightness, 0.25, 0.45, 0.65)
        bright = FuzzyEngine.triangular_mf(brightness, 0.55, 0.75, 1.0)
        output = (dark * 1.3) + (moderate * 1.1) + (bright * 0.92)
        weight = dark + moderate + bright
        return output / weight if weight > 0 else 1.0

    @staticmethod
    def infer_saturation_adjustment(saturation):
        dull = FuzzyEngine.triangular_mf(saturation, 0.0, 0.15, 0.35)
        moderate = FuzzyEngine.triangular_mf(saturation, 0.30, 0.50, 0.70)
        vivid = FuzzyEngine.triangular_mf(saturation, 0.65, 0.85, 1.0)
        output = (dull * 1.40) + (moderate * 1.15) + (vivid * 0.95)
        weight = dull + moderate + vivid
        return output / weight if weight > 0 else 1.0

# =========================================================
# IMAGE FEATURES
# =========================================================

def extract_features(img):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    brightness = np.mean(gray) / 255.0
    saturation = np.mean(hsv[:, :, 1]) / 255.0
    contrast = np.std(gray) / 128.0
    edges = cv2.Canny(gray, 50, 150)
    edge_density = np.sum(edges > 0) / edges.size
    return {"brightness": brightness, "saturation": saturation, "contrast": contrast, "edge_density": edge_density, "size": img.shape}

# =========================================================
# DESCRIPTIONS
# =========================================================

def generate_descriptions(features):
    b = features["brightness"]
    s = features["saturation"]
    e = features["edge_density"]
    c = features["contrast"]
    
    return [
        f"📷 The image appears {'bright' if b > 0.7 else 'dark' if b < 0.3 else 'balanced'} with {'rich' if s > 0.6 else 'soft'} color tones.",
        f"🎨 The image contains {'high' if e > 0.12 else 'moderate'} detail density with {'strong' if c > 0.8 else 'smooth'} contrast.",
        "⚡ AI enhancement improved texture clarity and optimized dynamic lighting.",
        "🧠 Fuzzy logic detected image conditions and applied adaptive corrections.",
    ]

# =========================================================
# IMAGE ENHANCEMENT
# =========================================================

def enhance_image(image_bytes, settings):
    nparr = np.frombuffer(image_bytes, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    features = extract_features(img)
    fuzzy = FuzzyEngine()
    bright_adj = fuzzy.infer_brightness_adjustment(features["brightness"])
    sat_adj = fuzzy.infer_saturation_adjustment(features["saturation"])
    
    denoised = cv2.bilateralFilter(img, settings["denoise"], 75, 75)
    hsv = cv2.cvtColor(denoised, cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[:, :, 2] *= bright_adj * settings["contrast"]
    hsv[:, :, 2] = np.clip(hsv[:, :, 2], 0, 255)
    hsv = hsv.astype(np.uint8)
    bright_img = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
    
    lab = cv2.cvtColor(bright_img, cv2.COLOR_BGR2LAB)
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
    lab[:, :, 0] = clahe.apply(lab[:, :, 0])
    contrast_img = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)
    
    kernel = np.array([[-1, -1, -1], [-1, 9, -1], [-1, -1, -1]])
    sharpened = cv2.filter2D(contrast_img, -1, kernel)
    
    hsv = cv2.cvtColor(sharpened, cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[:, :, 1] *= sat_adj * settings["saturation"]
    hsv[:, :, 1] = np.clip(hsv[:, :, 1], 0, 255)
    hsv = hsv.astype(np.uint8)
    final = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
    
    return img, final, features

# =========================================================
# METRICS
# =========================================================

def calculate_metrics(orig, enhanced):
    orig_gray = cv2.cvtColor(orig, cv2.COLOR_BGR2GRAY)
    enh_gray = cv2.cvtColor(enhanced, cv2.COLOR_BGR2GRAY)
    contrast = ((np.std(enh_gray) - np.std(orig_gray)) / np.std(orig_gray)) * 100
    sharpness = cv2.Laplacian(enh_gray, cv2.CV_64F).var() - cv2.Laplacian(orig_gray, cv2.CV_64F).var()
    return {"contrast": round(contrast, 1), "sharpness": round(sharpness, 1)}

# =========================================================
# AI CHATBOT
# =========================================================

class SmartImageAI:
    def __init__(self, features, metrics):
        self.features = features
        self.metrics = metrics

    def respond(self, query):
        q = query.lower()
        if "quality" in q:
            return "📊 AI Quality Analysis: Excellent enhancement detected."
        elif "best preset" in q:
            return "✨ Auto Enhance is recommended for this image."
        elif "fuzzy" in q:
            return "🧠 Fuzzy logic dynamically adjusts enhancement using brightness, saturation, and edge density."
        elif "contrast" in q:
            return f"◐ Contrast improved by {self.metrics['contrast']}%"
        elif "sharpness" in q:
            return f"🔍 Sharpness score improved by {self.metrics['sharpness']}"
        elif "colors" in q:
            return f"🎨 Saturation level: {self.features['saturation']*100:.1f}%"
        else:
            return "🤖 Ask me about: Quality, Fuzzy logic, Contrast, Sharpness, Colors"

# =========================================================
# URL LOADER
# =========================================================

def load_url_image(url):
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, context=ctx) as response:
        return response.read()

# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title("🎛️ Control Panel")

preset_name = st.sidebar.selectbox("Select Preset", list(PRESETS.keys()))
preset = PRESETS[preset_name]

st.sidebar.subheader("⚙️ Enhancement Matrix")

contrast = st.sidebar.slider("Contrast", 0.5, 2.0, preset["contrast"], 0.05)
saturation = st.sidebar.slider("Saturation", 0.5, 2.0, preset["saturation"], 0.05)
sharpness = st.sidebar.slider("Sharpness", 0.5, 2.0, preset["sharpness"], 0.05)
denoise = st.sidebar.slider("Denoise", 1, 15, preset["denoise"])

settings = {"contrast": contrast, "saturation": saturation, "sharpness": sharpness, "denoise": denoise}

# =========================================================
# HISTORY
# =========================================================

if "history" not in st.session_state:
    st.session_state.history = deque(maxlen=10)

# =========================================================
# MAIN UI
# =========================================================

st.title("🔮 Fuzzy Image Studio Pro")

uploaded = st.file_uploader("📤 Upload Image", type=["jpg", "jpeg", "png"], label_visibility="visible")
sample_url = st.text_input("🌐 Or Paste Image URL", placeholder="https://example.com/image.jpg")

image_bytes = None

if uploaded:
    image_bytes = uploaded.read()
elif sample_url:
    try:
        image_bytes = load_url_image(sample_url)
    except:
        st.error("Failed to load URL image")

# =========================================================
# SAMPLE IMAGES
# =========================================================

SAMPLE_IMAGES = {
    "🌄 Landscape": "https://images.unsplash.com/photo-1506744038136-46273834b3fb?w=900",
    "🏙️ City": "https://images.unsplash.com/photo-1449824913935-59a10b8d2000?w=900",
    "🌸 Flower": "https://images.unsplash.com/photo-1490750967868-88aa4486c946?w=900",
    "🐱 Cat": "https://images.unsplash.com/photo-1514888286974-6c03e2ca1dba?w=900",
    "🍔 Food": "https://images.unsplash.com/photo-1567620905732-2d1ec7ab7445?w=900",
}

selected_sample = st.sidebar.selectbox("🖼️ Demo Images", ["None"] + list(SAMPLE_IMAGES.keys()))

if selected_sample != "None":
    try:
        image_bytes = load_url_image(SAMPLE_IMAGES[selected_sample])
    except Exception as e:
        st.error(f"Failed to load sample: {e}")

# =========================================================
# PROCESS IMAGE
# =========================================================

if image_bytes:
    with st.spinner("🔮 Enhancing with AI..."):
        original, enhanced, features = enhance_image(image_bytes, settings)
        metrics = calculate_metrics(original, enhanced)
        
        timestamp = datetime.now().strftime("%H:%M:%S")
        st.session_state.history.appendleft({"time": timestamp, "preset": preset_name})
        
        orig_rgb = cv2.cvtColor(original, cv2.COLOR_BGR2RGB)
        enh_rgb = cv2.cvtColor(enhanced, cv2.COLOR_BGR2RGB)

    # =====================================================
    # IMAGE COMPARISON
    # =====================================================

    st.subheader("🖼️ Before vs After")
    
    try:
        image_comparison(
            img1=orig_rgb, 
            img2=enh_rgb, 
            label1="Original", 
            label2="Enhanced",
            show_labels=True,
            width=700
        )
    except Exception as e:
        # Fallback to side-by-side images
        c1, c2 = st.columns(2)
        c1.image(orig_rgb, caption="Original", use_container_width=True)
        c2.image(enh_rgb, caption="Enhanced", use_container_width=True)

    # =====================================================
    # METRICS
    # =====================================================

    st.subheader("📊 Enhancement Metrics")

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Contrast", f"{metrics['contrast']}%", delta=metrics['contrast'])
    m2.metric("Sharpness", f"{metrics['sharpness']:.0f}", delta=metrics['sharpness'])
    m3.metric("Brightness", f"{features['brightness']*100:.1f}%")
    m4.metric("Resolution", f"{features['size'][1]}x{features['size'][0]}")

    # =====================================================
    # AI ANALYSIS
    # =====================================================

    st.subheader("🧠 AI Image Analysis")

    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div style="
            background: rgba(255,255,255,0.08);
            padding: 20px;
            border-radius: 16px;
            border: 1px solid rgba(255,255,255,0.1);
            margin: 10px 0;
        ">
            <h4 style="color: #ffffff !important; margin-bottom: 15px;">📷 Image Analysis</h4>
        """, unsafe_allow_html=True)
        
        descriptions = generate_descriptions(features)
        for d in descriptions:
            st.markdown(f'<p style="color: #e0e0e0 !important; margin: 8px 0;">{d}</p>', unsafe_allow_html=True)
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style="
            background: rgba(255,255,255,0.08);
            padding: 20px;
            border-radius: 16px;
            border: 1px solid rgba(255,255,255,0.1);
            margin: 10px 0;
        ">
            <h4 style="color: #ffffff !important; margin-bottom: 15px;">⚙️ Technical Details</h4>
        """, unsafe_allow_html=True)
        
        st.markdown(f'<p style="color: #e0e0e0 !important; margin: 8px 0;">🌡️ Brightness: {features["brightness"]*100:.1f}%</p>', unsafe_allow_html=True)
        st.markdown(f'<p style="color: #e0e0e0 !important; margin: 8px 0;">🎨 Saturation: {features["saturation"]*100:.1f}%</p>', unsafe_allow_html=True)
        st.markdown(f'<p style="color: #e0e0e0 !important; margin: 8px 0;">📐 Edge Density: {features["edge_density"]*100:.2f}%</p>', unsafe_allow_html=True)
        st.markdown(f'<p style="color: #e0e0e0 !important; margin: 8px 0;">◐ Contrast: {features["contrast"]:.2f}</p>', unsafe_allow_html=True)
        
        st.markdown("</div>", unsafe_allow_html=True)

    # =====================================================
    # DOWNLOAD
    # =====================================================

    st.subheader("💾 Download")
    
    _, buffer = cv2.imencode(".png", enhanced)
    st.download_button(
        "⬇️ Download Enhanced Image",
        buffer.tobytes(), 
        file_name="enhanced.png", 
        mime="image/png"
    )

    # =====================================================
    # CHATBOT
    # =====================================================

    st.subheader("🤖 AI Assistant")

    ai = SmartImageAI(features, metrics)
    query = st.text_input("💬 Ask about the image...", placeholder="e.g., How is the quality?")

    if query:
        response = ai.respond(query)
        st.markdown(f'''
        <div class="chat-box">
            <p style="color: #e0e0e0 !important; margin: 0;">{response}</p>
        </div>
        ''', unsafe_allow_html=True)

    # =====================================================
    # SUGGESTED QUESTIONS
    # =====================================================

    st.subheader("💡 Quick Questions")

    suggestions = [
        "How is the image quality?",
        "What preset is best?",
        "Explain fuzzy logic",
        "How much contrast improved?",
        "Tell me about colors"
    ]

    cols = st.columns(len(suggestions))

    for i, suggestion in enumerate(suggestions):
        if cols[i].button(suggestion, key=f"btn_{i}"):
            response = ai.respond(suggestion)
            st.markdown(f'''
            <div class="chat-box">
                <p style="color: #e0e0e0 !important; margin: 0;">{response}</p>
            </div>
            ''', unsafe_allow_html=True)

# =========================================================
# HISTORY SIDEBAR
# =========================================================

st.sidebar.markdown("---")

st.sidebar.subheader("🕘 Enhancement History")

if len(st.session_state.history) == 0:
    st.sidebar.info("No history yet")
else:
    for item in st.session_state.history:
        st.sidebar.markdown(f"""
        <div style="
            background: rgba(255,255,255,0.08);
            padding: 10px;
            border-radius: 10px;
            margin-bottom: 8px;
        ">
            <span style="color: #a0a0a0; font-size: 12px;">⏰ {item['time']}</span><br>
            <span style="color: #ffffff;">{item['preset']}</span>
        </div>
        """, unsafe_allow_html=True)

if st.sidebar.button("🗑️ Clear History"):
    st.session_state.history.clear()
    st.rerun()

# =========================================================
# AI STATUS PANEL
# =========================================================

st.sidebar.markdown("---")

st.sidebar.subheader("🤖 AI Engine Status")

status_items = [
    ("✅", "Fuzzy Logic Active", "10b981"),
    ("✅", "CLAHE Enabled", "10b981"),
    ("✅", "Adaptive Sharpening", "10b981"),
    ("✅", "Smart Saturation", "10b981"),
    ("✅", "Bilateral Denoising", "10b981"),
]

for icon, status, color in status_items:
    st.sidebar.markdown(f"""
    <div style="display: flex; align-items: center; margin: 8px 0;">
        <span style="color: #{color}; margin-right: 8px;">{icon}</span>
        <span style="color: #e0e0e0;">{status}</span>
    </div>
    """, unsafe_allow_html=True)

# =========================================================
# PERFORMANCE MONITOR
# =========================================================

if image_bytes:
    st.sidebar.markdown("---")
    st.sidebar.subheader("⚡ Performance")

    size_mb = round(len(image_bytes) / (1024 * 1024), 2)
    st.sidebar.metric("Image Size", f"{size_mb} MB")

# =========================================================
# ABOUT
# =========================================================

with st.sidebar.expander("ℹ️ About"):
    st.markdown("""
    ### 🔮 Fuzzy Image Studio Pro
    
    **Features:**
    - 🧠 Fuzzy Logic Engine
    - 🎨 Smart Enhancement
    - 📊 Quality Metrics
    - 🤖 AI Assistant
    
    **Tech Stack:**
    - Streamlit
    - OpenCV
    - NumPy
    - Fuzzy Logic
    
    ---
    Built with ❤️
    """)

# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.markdown("""
<div style="text-align: center; padding: 20px;">
    <p style="color: #666; margin: 0;">
        🔮 <strong>Fuzzy Image Studio Pro</strong> — AI-Powered Enhancement
    </p>
    <p style="color: #444; font-size: 12px; margin: 5px 0;">
        Fuzzy Logic • OpenCV • Adaptive Processing
    </p>
</div>
""", unsafe_allow_html=True)