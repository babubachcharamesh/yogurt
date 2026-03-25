import streamlit as st
import textwrap
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import random
import base64
from PIL import Image
import requests
from io import BytesIO

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="The Global Odyssey of Yogurt",
    page_icon="🥛",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- CUSTOM CSS & HTML INJECTIONS ---
def inject_css():
    st.markdown(textwrap.dedent("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=Lato:wght@300;400;700&display=swap');
    
    :root {
        --primary: #FDCB6E;
        --secondary: #D63031;
        --dark: #2D3436;
        --light: #F5F6FA;
        --accent: #00B894;
    }
    
    body {
        font-family: 'Lato', sans-serif;
        background-color: #1a1a1a;
        color: var(--light);
    }
    
    h1, h2, h3, h4 {
        font-family: 'Playfair Display', serif;
    }
    
    /* Cinematic Intro Animation */
    .cinematic-bg {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: radial-gradient(circle at center, #2c3e50 0%, #000000 100%);
        z-index: -1;
        animation: pulse 10s infinite;
    }
    
    @keyframes pulse {
        0% { opacity: 0.8; }
        50% { opacity: 1; }
        100% { opacity: 0.8; }
    }
    
    /* Glassmorphism Cards */
    .glass-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 20px;
        padding: 2rem;
        margin: 1rem 0;
        transition: all 0.3s ease;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
    }
    
    .glass-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 40px 0 rgba(31, 38, 135, 0.5);
        border: 1px solid rgba(255, 255, 255, 0.3);
    }
    
    /* Timeline Styles */
    .timeline-container {
        position: relative;
        padding: 2rem 0;
    }
    
    .timeline-line {
        position: absolute;
        top: 50%;
        left: 0;
        right: 0;
        height: 4px;
        background: linear-gradient(90deg, var(--primary), var(--secondary));
        transform: translateY(-50%);
    }
    
    .timeline-item {
        position: relative;
        display: inline-block;
        margin: 0 2rem;
        cursor: pointer;
        transition: transform 0.3s;
    }
    
    .timeline-item:hover {
        transform: scale(1.1);
    }
    
    .timeline-dot {
        width: 20px;
        height: 20px;
        background: var(--primary);
        border-radius: 50%;
        border: 3px solid white;
        box-shadow: 0 0 10px var(--primary);
    }
    
    /* Bacteria Animation Canvas */
    #bacteria-canvas {
        border-radius: 15px;
        background: radial-gradient(circle, #2d3436 0%, #000000 100%);
        box-shadow: inset 0 0 20px rgba(0,0,0,0.5);
    }
    
    /* Typewriter Effect */
    .typewriter h1 {
        overflow: hidden;
        border-right: .15em solid orange;
        white-space: nowrap;
        margin: 0 auto;
        letter-spacing: .15em;
        animation: typing 3.5s steps(40, end), blink-caret .75s step-end infinite;
    }
    
    @keyframes typing {
        from { width: 0 }
        to { width: 100% }
    }
    
    @keyframes blink-caret {
        from, to { border-color: transparent }
        50% { border-color: orange; }
    }
    
    /* Custom Scrollbar */
    ::-webkit-scrollbar {
        width: 10px;
    }
    ::-webkit-scrollbar-track {
        background: #1a1a1a;
    }
    ::-webkit-scrollbar-thumb {
        background: var(--primary);
        border-radius: 5px;
    }
    </style>
    """), unsafe_allow_html=True)

inject_css()

# --- DATA STRUCTURES ---

# Comprehensive Timeline Data
timeline_data = [
    {
        "year": "10,000 BCE",
        "title": "Neolithic Discovery",
        "location": "Çatalhöyük, Anatolia",
        "description": "First evidence of yogurt production in ancient Turkey. Milk carried in animal stomach bags ferments naturally.",
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/2/2f/%C3%87atalh%C3%B6y%C3%BCk_after_the_first_excavations.jpg/640px-%C3%87atalh%C3%B6y%C3%BCk_after_the_first_excavations.jpg",
        "details": "Archaeologists discovered pottery shards with milk residue. The Thracians called it 'thick milk'. Some theories suggest ants were used as starter cultures."
    },
    {
        "year": "5,000 BCE",
        "title": "Mesopotamian Spread",
        "location": "Fertile Crescent",
        "description": "Fermented milk becomes staple in Sumer and Akkad. Written records on clay tablets.",
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8f/Standard_of_Ur_-_War.jpg/640px-Standard_of_Ur_-_War.jpg",
        "details": "The Sumerians developed early dairy farming. 'Mast' appears in Persian records."
    },
    {
        "year": "1,500 BCE",
        "title": "Vedic References",
        "location": "Indian Subcontinent",
        "description": "Rigveda mentions 'dahi' as sacred food. Ayurvedic texts prescribe it for digestion.",
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3c/Rigveda_MS2097.jpg/640px-Rigveda_MS2097.jpg",
        "details": "Dahi is offered to gods in Hindu rituals. The combination of rice and yogurt (curd rice) becomes a South Indian staple."
    },
    {
        "year": "400 BCE",
        "title": "Hippocratic Medicine",
        "location": "Ancient Greece",
        "description": "Hippocrates prescribes sour milk for digestive disorders.",
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/a/aa/Hippocrates_rubens.jpg/480px-Hippocrates_rubens.jpg",
        "details": "The Greeks consumed 'oxygala' (sour milk). This laid groundwork for the 'longevity theory' later."
    },
    {
        "year": "1200 CE",
        "title": "Genghis Khan's Logistics",
        "location": "Mongol Empire",
        "description": "Airag (fermented mare's milk) fuels Mongol conquests. High caloric value and portability.",
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4c/YuanEmperorAlbumGenghisPortrait.jpg/480px-YuanEmperorAlbumGenghisPortrait.jpg",
        "details": "Mongol warriors carried dried yogurt 'kurt' that could sustain them for weeks. Marco Polo noted this practice."
    },
    {
        "year": "1492",
        "title": "Columbian Exchange",
        "location": "Europe/Americas",
        "description": "Dairy cattle arrive in the Americas, but yogurt remains rare until 20th century.",
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c2/Portrait_of_a_Man%2C_Said_to_be_Christopher_Columbus.jpg/480px-Portrait_of_a_Man%2C_Said_to_be_Christopher_Columbus.jpg",
        "details": "While milk and cheese spread, yogurt culture did not transfer significantly until much later."
    },
    {
        "year": "1905",
        "title": "The Bulgarian Bacillus",
        "location": "Geneva, Switzerland",
        "description": "Dr. Stamen Grigorov identifies Lactobacillus bulgaricus.",
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/9/9c/Stamen_Grigorov.jpg/440px-Stamen_Grigorov.jpg",
        "details": "Using his wife's homemade yogurt from Studen Izvor, Bulgaria, Grigorov discovered the rod-shaped bacteria responsible for fermentation."
    },
    {
        "year": "1908",
        "title": "Metchnikoff's Theory",
        "location": "Paris, France",
        "description": "Nobel laureate links Bulgarian longevity to yogurt consumption.",
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4a/Ilya_Metchnikoff_nobel.jpg/480px-Ilya_Metchnikoff_nobel.jpg",
        "details": "Metchnikoff's 'The Prolongation of Life' claims yogurt suppresses 'putrefactive bacteria' in the gut. Sparks global craze."
    },
    {
        "year": "1919",
        "title": "Danone Founded",
        "location": "Barcelona, Spain",
        "description": "Isaac Carasso starts selling yogurt as medicinal food in pharmacies.",
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/1/1d/Danone_logo_2021.png/640px-Danone_logo_2021.png",
        "details": "Named after his son Daniel's nickname. Initially sold only with doctor's prescription for digestive ailments."
    },
    {
        "year": "1942",
        "title": "Dannon in America",
        "location": "New York, USA",
        "description": "Daniel Carasso flees WWII and introduces fruit-on-the-bottom yogurt.",
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8f/Dannon_Headquarters.jpg/640px-Dannon_Headquarters.jpg",
        "details": "Strawberry and blueberry flavors are added to appeal to American tastes. The health food movement begins."
    },
    {
        "year": "2005",
        "title": "Greek Revolution",
        "location": "USA/Global",
        "description": "Chobani launches Greek yogurt, transforming the industry.",
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/6/6e/Chobani_Logo.svg/640px-Chobani_Logo.svg.png",
        "details": "Greek yogurt goes from 1% to 50% of US market share. High protein content appeals to fitness culture."
    },
    {
        "year": "2024",
        "title": "$126 Billion Industry",
        "location": "Global",
        "description": "Plant-based, high-protein, and functional yogurts dominate.",
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/2/2e/Supermarket_dairy_section.jpg/640px-Supermarket_dairy_section.jpg",
        "details": "Precision probiotics, lab-grown dairy proteins, and sustainable packaging define the new era."
    }
]

# Regional Data
regions = {
    "Balkans & Eastern Europe": {
        "countries": ["Bulgaria", "Greece", "Turkey", "Serbia"],
        "products": ["Kiselo Mlyako", "Straggisto", "Yoğurt", "Kefir"],
        "bacteria": "L. bulgaricus, S. thermophilus",
        "notes": "Birthplace of modern yogurt science. Strained varieties (Greek) have 2x protein.",
        "color": "#e17055"
    },
    "Caucasus": {
        "countries": ["Georgia", "Armenia"],
        "products": ["Matsoni", "Matsun"],
        "bacteria": "Thermophilic & Mesophilic mix",
        "notes": "Room temperature fermentation. Used in Khachapuri. Subject of GI disputes.",
        "color": "#fdcb6e"
    },
    "Central Asia": {
        "countries": ["Kazakhstan", "Kyrgyzstan", "Mongolia"],
        "products": ["Kumis", "Airag", "Shubat"],
        "bacteria": "Wild fermentation, L. acidophilus",
        "notes": "Mare and camel milk. 1-3% alcohol content. UNESCO heritage status for Airag.",
        "color": "#00b894"
    },
    "Middle East": {
        "countries": ["Iran", "Lebanon", "Iraq", "Turkey"],
        "products": ["Mast", "Laban", "Leben", "Ayran"],
        "bacteria": "Traditional starters",
        "notes": "Savory applications dominate. Mast-o-Khiar, Labneh. Cooling properties in hot climates.",
        "color": "#0984e3"
    },
    "South Asia": {
        "countries": ["India", "Nepal", "Tibet"],
        "products": ["Dahi", "Juju Dhau", "Yak Yogurt"],
        "bacteria": "L. delbrueckii, wild cultures",
        "notes": "Ayurvedic medicine. Lassi, Chaas, Raita. Sweet Mishti Doi in Bengal.",
        "color": "#6c5ce7"
    },
    "East Asia": {
        "countries": ["China", "Japan", "Korea"],
        "products": ["Suan Nai", "Yakult", "Nai Lao"],
        "bacteria": "L. casei Shirota, Bifidus",
        "notes": "Japan leads in functional probiotics. Yakult created the 'shot' category.",
        "color": "#e84393"
    },
    "Africa": {
        "countries": ["Ethiopia", "Kenya", "Nigeria", "South Africa"],
        "products": ["Ergo", "Mursik", "Nono", "Amasi"],
        "bacteria": "Wild forest cultures, ash starters",
        "notes": "Smoked gourd fermentation (Mursik). Blood-milk mixtures (Maasai).",
        "color": "#d63031"
    },
    "Nordics": {
        "countries": ["Iceland", "Sweden", "Finland"],
        "products": ["Skyr", "Filmjölk", "Viili"],
        "bacteria": "Mesophilic cultures",
        "notes": "Skyr is technically cheese but eaten as yogurt. Viking heritage. High protein, low fat.",
        "color": "#74b9ff"
    }
}

# Nutrition Comparison Data
nutrition_data = pd.DataFrame({
    "Type": ["Regular", "Greek", "Skyr", "Kefir", "Goat Milk", "Plant-Based (Avg)"],
    "Protein (g)": [8, 20, 25, 4, 9, 3],
    "Fat (g)": [8, 10, 0.2, 3, 10, 4],
    "Carbs (g)": [12, 8, 4, 12, 11, 15],
    "Probiotics (CFU)": [1e8, 1e9, 1e9, 1e10, 1e8, 1e7],
    "Lactose (g)": [9, 4, 3, 7, 9, 0]
})

# --- APP SECTIONS ---

def show_intro():
    st.markdown(textwrap.dedent("""
    <div style="text-align: center; padding: 3rem 0;">
        <h1 style="font-size: 4rem; color: #FDCB6E; text-shadow: 2px 2px 4px #000;">
            The Global Odyssey of Yogurt
        </h1>
        <p style="font-size: 1.5rem; color: #ddd; font-style: italic;">
            From Neolithic Anatolia to the $126 Billion Superfood Empire
        </p>
    </div>
    """), unsafe_allow_html=True)
    
    # Animated particles background using HTML canvas
    st.markdown(textwrap.dedent("""
    <canvas id="particleCanvas" style="position: fixed; top: 0; left: 0; width: 100%; height: 100%; z-index: -1; opacity: 0.3;"></canvas>
    <script>
        const canvas = document.getElementById('particleCanvas');
        const ctx = canvas.getContext('2d');
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
        
        const particles = [];
        for(let i=0; i<50; i++) {
            particles.push({
                x: Math.random() * canvas.width,
                y: Math.random() * canvas.height,
                r: Math.random() * 3,
                dx: (Math.random() - 0.5) * 0.5,
                dy: (Math.random() - 0.5) * 0.5
            });
        }
        
        function animate() {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
            ctx.fillStyle = '#FDCB6E';
            particles.forEach(p => {
                ctx.beginPath();
                ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
                ctx.fill();
                p.x += p.dx;
                p.y += p.dy;
                if(p.x < 0 || p.x > canvas.width) p.dx *= -1;
                if(p.y < 0 || p.y > canvas.height) p.dy *= -1;
            });
            requestAnimationFrame(animate);
        }
        animate();
    </script>
    """), unsafe_allow_html=True)

def show_timeline():
    st.header("⏳ The Cinematic Timeline")
    st.markdown("Explore 12,000 years of yogurt history through key moments.")
    
    # Create interactive timeline
    cols = st.columns(len(timeline_data))
    for idx, (col, event) in enumerate(zip(cols, timeline_data)):
        with col:
            st.markdown(textwrap.dedent(f"""
            <div style="text-align: center; cursor: pointer;" onclick="document.getElementById('detail_{idx}').scrollIntoView({{behavior: 'smooth'}});">
                <div style="width: 20px; height: 20px; background: {'#FDCB6E' if idx % 2 == 0 else '#D63031'}; 
                     border-radius: 50%; margin: 0 auto; border: 3px solid white; box-shadow: 0 0 10px {'#FDCB6E' if idx % 2 == 0 else '#D63031'};">
                </div>
                <p style="font-size: 0.8rem; margin-top: 0.5rem; font-weight: bold; color: {'#FDCB6E' if idx % 2 == 0 else '#D63031'};">
                    {event['year']}
                </p>
            </div>
            """), unsafe_allow_html=True)
    
    st.markdown("<div style='height: 4px; background: linear-gradient(90deg, #FDCB6E, #D63031); margin: -20px 0 40px 0; border-radius: 2px;'></div>", unsafe_allow_html=True)
    
    # Detailed Event Cards
    selected_event = st.selectbox("🔍 Jump to Era:", range(len(timeline_data)), 
                                  format_func=lambda x: f"{timeline_data[x]['year']}: {timeline_data[x]['title']}")
    
    event = timeline_data[selected_event]
    
    col1, col2 = st.columns([1, 2])
    with col1:
        try:
            response = requests.get(event['image'], timeout=5)
            img = Image.open(BytesIO(response.content))
            st.image(img, use_container_width=True, caption=f"{event['location']}")
        except:
            st.image("https://via.placeholder.com/400x300?text=Yogurt+History", use_container_width=True)
    
    with col2:
        st.markdown(textwrap.dedent(f"""
        <div class="glass-card">
            <h2 style="color: #FDCB6E; margin-bottom: 1rem;">{event['title']}</h2>
            <h4 style="color: #ddd; margin-bottom: 1rem;">📍 {event['location']} | 📅 {event['year']}</h4>
            <p style="font-size: 1.1rem; line-height: 1.6;">{event['description']}</p>
            <hr style="border-color: rgba(255,255,255,0.1); margin: 1.5rem 0;">
            <p style="font-style: italic; color: #b2bec3;">{event['details']}</p>
        </div>
        """), unsafe_allow_html=True)

def show_bacteria_lab():
    st.header("🧬 The Bacteria Lab: Interactive Simulation")
    st.markdown("Witness the symbiotic dance of *Lactobacillus bulgaricus* and *Streptococcus thermophilus*.")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # HTML5 Canvas Animation for Bacteria
        st.markdown(textwrap.dedent("""
        <canvas id="bacteriaCanvas" width="800" height="400" style="border-radius: 15px; background: radial-gradient(circle, #2d3436 0%, #000000 100%); width: 100%;"></canvas>
        <script>
            const canvas = document.getElementById('bacteriaCanvas');
            const ctx = canvas.getContext('2d');
            
            const lb = []; // L. bulgaricus (rods)
            const st = []; // S. thermophilus (cocci/chains)
            
            // Initialize bacteria
            for(let i=0; i<15; i++) {
                lb.push({x: Math.random()*canvas.width, y: Math.random()*canvas.height, angle: Math.random()*Math.PI*2, speed: 0.5});
            }
            for(let i=0; i<30; i++) {
                st.push({x: Math.random()*canvas.width, y: Math.random()*canvas.height, offset: Math.random()*Math.PI*2});
            }
            
            let ph = 6.5;
            let temp = 43;
            
            function drawBacteria() {
                ctx.clearRect(0, 0, canvas.width, canvas.height);
                
                // Draw L. bulgaricus (yellow rods)
                ctx.fillStyle = '#FDCB6E';
                lb.forEach(b => {
                    ctx.save();
                    ctx.translate(b.x, b.y);
                    ctx.rotate(b.angle);
                    ctx.fillRect(-8, -3, 16, 6);
                    ctx.restore();
                    
                    // Move slowly
                    b.x += Math.cos(b.angle) * b.speed;
                    b.y += Math.sin(b.angle) * b.speed;
                    
                    // Bounce
                    if(b.x < 0 || b.x > canvas.width) b.angle = Math.PI - b.angle;
                    if(b.y < 0 || b.y > canvas.height) b.angle = -b.angle;
                });
                
                // Draw S. thermophilus (red spheres in chains)
                ctx.fillStyle = '#D63031';
                st.forEach((b, i) => {
                    const chainX = b.x + Math.sin(Date.now()/1000 + b.offset) * 10;
                    const chainY = b.y + Math.cos(Date.now()/1000 + b.offset) * 5;
                    
                    // Draw chain of 3 spheres
                    for(let j=0; j<3; j++) {
                        ctx.beginPath();
                        ctx.arc(chainX + j*6, chainY, 4, 0, Math.PI*2);
                        ctx.fill();
                    }
                });
                
                // pH indicator
                ctx.fillStyle = 'white';
                ctx.font = '16px Arial';
                ctx.fillText(`pH: ${ph.toFixed(1)} (Acidifying)`, 20, 30);
                ctx.fillText(`Temp: ${temp}°C (Optimal)`, 20, 50);
                
                // Acidification effect
                if(ph > 4.0) ph -= 0.005;
                
                requestAnimationFrame(drawBacteria);
            }
            drawBacteria();
        </script>
        """), unsafe_allow_html=True)
        
        st.info("💡 **The Science**: *L. bulgaricus* (rods) breaks down proteins for *S. thermophilus* (spheres). In return, *S. thermophilus* produces formic acid and CO2 that stimulates the rods. This symbiosis acidifies milk to pH 4.6, causing casein proteins to coagulate.")
    
    with col2:
        st.subheader("Fermentation Controls")
        temp = st.slider("Temperature (°C)", 30, 50, 43, help="Optimal range for thermophilic bacteria")
        time = st.slider("Time (hours)", 1, 12, 6)
        milk_type = st.selectbox("Milk Type", ["Cow (Standard)", "Sheep (Rich)", "Goat (Digestible)", "Yak (High Protein)", "Mare (Sweet)"])
        
        if st.button("Start Fermentation", type="primary"):
            with st.spinner("Bacteria are working..."):
                import time as t
                progress_bar = st.progress(0)
                for i in range(100):
                    t.sleep(0.05)
                    progress_bar.progress(i + 1)
                st.success("✅ Yogurt Ready! pH 4.4 reached. Texture: Creamy. Flavor: Tangy.")
                st.balloons()

def show_world_map():
    st.header("🌍 Global Traditions Explorer")
    st.markdown("Click on a region to discover unique yogurt cultures.")
    
    # Create a visual grid map representation
    cols = st.columns(4)
    region_list = list(regions.items())
    
    for idx, (col, (region_name, data)) in enumerate(zip(cols * 2, region_list)):
        with col:
            st.markdown(textwrap.dedent(f"""
            <div style="background: {data['color']}; padding: 1.5rem; border-radius: 15px; margin: 0.5rem; 
                 box-shadow: 0 4px 15px rgba(0,0,0,0.3); cursor: pointer; transition: transform 0.2s;"
                 onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                <h3 style="color: white; margin: 0; font-size: 1.1rem;">{region_name}</h3>
                <p style="color: rgba(255,255,255,0.9); font-size: 0.8rem; margin: 0.5rem 0;">
                    {', '.join(data['countries'][:2])}...
                </p>
            </div>
            """), unsafe_allow_html=True)
            
            if st.button(f"Explore {region_name}", key=f"btn_{idx}"):
                st.session_state.selected_region = region_name
    
    # Show detailed view if selected
    if 'selected_region' in st.session_state:
        region = st.session_state.selected_region
        data = regions[region]
        
        st.markdown("---")
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.markdown(textwrap.dedent(f"""
            <div class="glass-card" style="border-left: 5px solid {data['color']};">
                <h2 style="color: {data['color']};">{region}</h2>
                <h4>Countries:</h4>
                <p>{', '.join(data['countries'])}</p>
                <h4>Signature Products:</h4>
                <ul>
                    {''.join([f'<li>{p}</li>' for p in data['products']])}
                </ul>
                <h4>Bacterial Profile:</h4>
                <p><code>{data['bacteria']}</code></p>
            </div>
            """), unsafe_allow_html=True)
        
        with col2:
            st.markdown(textwrap.dedent(f"""
            <div class="glass-card">
                <h3 style="color: #FDCB6E;">Cultural Notes</h3>
                <p style="font-size: 1.1rem; line-height: 1.6;">{data['notes']}</p>
                <div style="margin-top: 2rem; padding: 1rem; background: rgba(0,0,0,0.3); border-radius: 10px;">
                    <h4>🍽️ Traditional Serving</h4>
                    <p style="font-style: italic;">
                        {random.choice([
                            "Served with honey and walnuts for breakfast",
                            "Used as a marinade for tenderizing meats",
                            "Mixed with rice as a cooling side dish",
                            "Diluted with water as a refreshing drink (Ayran)",
                            "Strained into Labneh and rolled in spices"
                        ])}
                    </p>
                </div>
            </div>
            """), unsafe_allow_html=True)

def show_nutrition():
    st.header("📊 Nutritional Intelligence")
    
    tab1, tab2, tab3 = st.tabs(["Protein Comparison", "Probiotic Power", "Market Growth"])
    
    with tab1:
        fig = px.bar(nutrition_data, x="Type", y="Protein (g)", 
                     color="Protein (g)", color_continuous_scale="YlOrRd",
                     title="Protein Content by Yogurt Type (per 200g serving)")
        fig.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
                         font_color='white', title_font_color='#FDCB6E')
        st.plotly_chart(fig, use_container_width=True)
        st.caption("Skyr and Greek yogurt lead in protein density due to straining process.")
    
    with tab2:
        fig2 = px.scatter(nutrition_data, x="Carbs (g)", y="Probiotics (CFU)", 
                         size="Protein (g)", color="Type",
                         log_y=True, size_max=60,
                         title="Probiotic Density vs. Carbohydrate Content")
        fig2.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
                          font_color='white')
        st.plotly_chart(fig2, use_container_width=True)
        st.caption("Kefir contains the highest CFU count due to diverse yeast and bacterial cultures.")
    
    with tab3:
        years = [2018, 2020, 2022, 2024, 2026, 2028, 2030]
        market_size = [85, 92, 105, 126, 142, 158, 177]
        fig3 = go.Figure()
        fig3.add_trace(go.Scatter(x=years, y=market_size, fill='tozeroy',
                                  mode='lines+markers', line=dict(color='#FDCB6E', width=3),
                                  marker=dict(size=10, color='#D63031')))
        fig3.update_layout(title="Global Yogurt Market Projection ($ Billions)",
                          plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
                          font_color='white', xaxis_title="Year", yaxis_title="Market Size ($B)")
        st.plotly_chart(fig3, use_container_width=True)

def show_yogurt_oracle():
    st.header("🔮 The Yogurt Oracle")
    st.markdown("Ask any question about yogurt history, science, or culture.")
    
    user_question = st.text_input("Your Question:", placeholder="e.g., 'Why is Bulgarian yogurt special?'")
    
    if user_question:
        responses = [
            "The magic of Bulgarian yogurt lies in *Lactobacillus delbrueckii* subsp. *bulgaricus*, which was first isolated by Dr. Stamen Grigorov in 1905. The unique climate and flora of Bulgaria contribute to specific phage-resistant strains.",
            "Mongolian Airag is alcoholic (1-3%) because mare's milk contains more sugar than cow's milk, allowing yeasts to produce alcohol alongside bacterial fermentation.",
            "Greek yogurt isn't actually from Greece historically—it's a marketing term popularized in the US. The traditional Balkan product is 'Kiselo Mlyako' (Bulgaria) or 'Straggisto' (Greece).",
            "The Caucasus dispute: Both Georgia and Armenia claim Matsoni/Matsun. Georgia holds the EU PGI (Protected Geographical Indication), but Armenia argues the culture predates modern borders.",
            "Ayurveda recommends consuming dahi at lunch for digestion, but warns against it at dinner as it increases 'Kapha' (mucus).",
            "Skyr contains 3x the protein of regular yogurt because it's technically a cheese—whey is strained out completely, leaving casein-rich curds."
        ]
        
        # Simple keyword matching for demo
        answer = random.choice(responses)
        if "bulgar" in user_question.lower():
            answer = responses[0]
        elif "mongol" in user_question.lower() or "airag" in user_question.lower():
            answer = responses[1]
        elif "greek" in user_question.lower():
            answer = responses[2]
        elif "caucasus" in user_question.lower() or "georgia" in user_question.lower():
            answer = responses[3]
        
        st.markdown(textwrap.dedent(f"""
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
             padding: 2rem; border-radius: 20px; margin-top: 2rem; border: 2px solid rgba(255,255,255,0.2);">
            <h4 style="color: #FDCB6E; margin-bottom: 1rem;">🔮 The Oracle Speaks:</h4>
            <p style="font-size: 1.2rem; color: white; line-height: 1.6;">{answer}</p>
        </div>
        """), unsafe_allow_html=True)

def show_recipe_lab():
    st.header("🧪 The Experimental Kitchen")
    
    base = st.selectbox("Choose Your Base", ["Cow Milk", "Sheep Milk", "Goat Milk", "Coconut Milk", "Oat Milk"])
    culture = st.selectbox("Select Culture", ["Traditional Bulgarian", "Greek Strain", "Kefir Grains", "Wild Fermentation", "Vegan Starter"])
    flavor = st.multiselect("Flavor Profile", ["Plain/Tangy", "Honey Sweet", "Savory (Garlic/Dill)", "Fruity", "Spiced (Cardamom)"])
    
    if st.button("Generate Recipe", type="primary"):
        st.markdown(textwrap.dedent("""
        <div style="background: rgba(0,0,0,0.5); padding: 2rem; border-radius: 15px; border: 1px solid #FDCB6E;">
            <h3 style="color: #FDCB6E;">Your Custom Creation</h3>
        """), unsafe_allow_html=True)
        
        if base == "Sheep Milk" and "Traditional Bulgarian" in culture:
            st.write("**The Anatolian Shepherd**: Heat sheep milk to 85°C, cool to 43°C. Inoculate with heirloom Bulgarian culture. Ferment 8 hours. Result: Ultra-creamy, high-fat yogurt with natural sweetness from sheep milk lactose.")
        elif "Kefir Grains" in culture:
            st.write("**The Caucasus Elixir**: Add kefir grains to room temperature milk. Ferment 24 hours at ambient temperature. Strain grains. Result: Effervescent, slightly alcoholic, complex flavor profile with 30+ microbial strains.")
        elif "Coconut Milk" in base:
            st.write("**The Tropical Vegan**: Use full-fat coconut cream. Add tapioca starch for thickness. Inoculate with vegan-specific strains (*L. rhamnosus*). Ferment 12 hours. Result: Dairy-free, tangy, rich in MCT fats.")
        else:
            st.write("**Fusion Yogurt**: Your combination creates a unique probiotic profile. Fermentation time may vary. Expect complex flavors!")
        
        st.markdown("</div>", unsafe_allow_html=True)

# --- MAIN APP LOGIC ---

def main():
    # Navigation
    st.sidebar.title("🥛 Navigation")
    page = st.sidebar.radio("Go to:", [
        "🏠 Cinematic Intro",
        "⏳ Interactive Timeline", 
        "🧬 The Bacteria Lab",
        "🌍 Global Traditions",
        "📊 Nutritional Data",
        "🔮 Yogurt Oracle",
        "🧪 Experimental Kitchen"
    ])
    
    # Page routing
    if "Intro" in page:
        show_intro()
        # Show featured stats
        cols = st.columns(3)
        stats = [
            ("12,000+", "Years of History"),
            ("126 Billion", "USD Market 2024"),
            ("2 Species", "Essential Bacteria")
        ]
        for col, (num, label) in zip(cols, stats):
            with col:
                st.markdown(textwrap.dedent(f"""
                <div style="text-align: center; padding: 2rem; background: rgba(255,255,255,0.05); border-radius: 15px; margin: 1rem 0;">
                    <h1 style="color: #FDCB6E; font-size: 3rem; margin: 0;">{num}</h1>
                    <p style="color: #ddd; font-size: 1.1rem;">{label}</p>
                </div>
                """), unsafe_allow_html=True)
                
    elif "Timeline" in page:
        show_timeline()
    elif "Bacteria" in page:
        show_bacteria_lab()
    elif "Global" in page:
        show_world_map()
    elif "Nutritional" in page:
        show_nutrition()
    elif "Oracle" in page:
        show_yogurt_oracle()
    elif "Kitchen" in page:
        show_recipe_lab()
    
    # Footer
    st.markdown("---")
    st.markdown(textwrap.dedent("""
    <div style="text-align: center; color: #636e72; padding: 2rem;">
        <p>Created with Streamlit | Data sources: Academic journals, FAO, Danone Archives, Metchnikoff Institute</p>
        <p style="font-size: 0.8rem;">© 2024 The Global Yogurt Odyssey Project</p>
    </div>
    """), unsafe_allow_html=True)

if __name__ == "__main__":
    main()
