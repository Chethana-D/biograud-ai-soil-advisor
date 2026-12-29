import streamlit as st
import pandas as pd

# Page Configuration
st.set_page_config(
    page_title="BioGraud AI | Soil & Organic Pest Advisor",
    page_icon="🌱",
    layout="wide"
)

# Custom Header Styling
st.markdown("""
    <style>
    .main-header {
        background-color: #0d7377;
        padding: 1.2rem;
        border-radius: 8px;
        color: white;
        margin-bottom: 1.5rem;
    }
    .main-header h1 {
        margin: 0;
        font-size: 1.8rem;
    }
    .main-header p {
        margin: 0.3rem 0 0 0;
        font-size: 0.95rem;
        opacity: 0.9;
    }
    </style>
    <div class="main-header">
        <h1>🌱 BioGraud AI — Soil-Based Pesticide & Organic Farming Advisor</h1>
        <p>Community Project (1BCP308) | Sri Siddhartha School of Engineering (SSSE), Tumakuru | Grounded in ICAR-KVK Hirehalli Field Insights</p>
    </div>
""", unsafe_allow_html=True)

# Knowledge Base tailored to Tumakuru Horticultural & Field Crops (Verified with KVK Hirehalli)
CROP_PEST_DB = {
    ("Tomato", "Fruit Borer (Helicoverpa armigera)"): {
        "etl_threshold": "1 larva per plant or 5% damaged fruits",
        "organic_remedies": [
            {"name": "Pheromone Traps (Helilure)", "dosage": "5 traps / acre", "prep": "Install at crop canopy height for mass trapping of male moths."},
            {"name": "Neem Seed Kernel Extract (NSKE 5%)", "dosage": "50 ml / liter of water", "prep": "Soak 5 kg crushed neem seed powder overnight in 10L water, filter, and dilute to 100L."},
            {"name": "Bacillus thuringiensis (Bt)", "dosage": "2 g / liter of water", "prep": "Spray during evening hours targeting early-instar larvae."}
        ],
        "chemical_fallback": {
            "name": "Emamectin Benzoate 5% SG",
            "dosage": "0.4 g / liter of water (80 g / acre)",
            "phi_days": 3,
            "precaution": "Wear gloves and mask. Do not spray during peak bee foraging hours."
        }
    },
    ("Tomato", "Early Blight / Leaf Spot"): {
        "etl_threshold": "10% lower leaf area showing concentric dark spots",
        "organic_remedies": [
            {"name": "Trichoderma viride Bio-Fungicide", "dosage": "5 g / liter of water", "prep": "Foliar spray at 15-day intervals; also enrich farmyard manure for root protection."},
            {"name": "Pseudomonas fluorescens", "dosage": "5 g / liter of water", "prep": "Apply as preventive foliar spray during humid post-monsoon weather."},
            {"name": "Sour Buttermilk / Panchagavya", "dosage": "30 ml / liter of water", "prep": "Dilute fermented solution and spray early morning to boost leaf immunity."}
        ],
        "chemical_fallback": {
            "name": "Mancozeb 75% WP",
            "dosage": "2.0 g / liter of water",
            "phi_days": 7,
            "precaution": "Avoid spraying if soil Organic Carbon is critically low (<0.4%) without adding compost."
        }
    },
    ("Pomegranate", "Bacterial Blight (Oily Spot)"): {
        "etl_threshold": "First appearance of water-soaked oily lesions on leaves/twigs",
        "organic_remedies": [
            {"name": "Orchard Sanitation & Pruning", "dosage": "Affected twigs", "prep": "Prune infected branches 2 inches below lesions and burn safely; sanitize secateurs."},
            {"name": "Bordeaux Mixture (1%)", "dosage": "10 g Copper Sulphate + 10 g Lime / liter", "prep": "Prepare fresh neutral pH solution before spraying."},
            {"name": "Neem Cake Soil Application", "dosage": "1–2 kg / plant", "prep": "Apply in root basin alongside vermicompost to strengthen plant defense."}
        ],
        "chemical_fallback": {
            "name": "Copper Oxychloride 50% WP",
            "dosage": "2.5 g / liter of water",
            "phi_days": 10,
            "precaution": "Strictly follow orchard hygiene; avoid excess nitrogen fertilizer during outbreak."
        }
    },
    ("Coconut", "Rhinoceros Beetle"): {
        "etl_threshold": "10% fronds showing characteristic V-shaped geometric cuts",
        "organic_remedies": [
            {"name": "Rhinolure Pheromone Trap", "dosage": "1 trap / 2 acres", "prep": "Hang bucket trap with pheromone sachet at 5 ft height."},
            {"name": "Metarhizium anisopliae (Green Muscardine Fungus)", "dosage": "250 g / manure pit", "prep": "Mix fungal spores into nearby compost/FYM pits to infect beetle grubs."},
            {"name": "Neem Cake + Sand Leaf Axil Filling", "dosage": "250 g Neem cake + 250 g sand / palm", "prep": "Fill innermost 3 leaf axils before monsoon onset."}
        ],
        "chemical_fallback": {
            "name": "Chlorantraniliprole 0.4% GR",
            "dosage": "10 g mixed with 200 g sand / palm",
            "phi_days": 15,
            "precaution": "Apply only in top leaf axils; avoid runoff into intercrops."
        }
    },
    ("Paddy", "Yellow Stem Borer"): {
        "etl_threshold": "10% dead hearts (vegetative) or 2% white ears (reproductive)",
        "organic_remedies": [
            {"name": "Trichogramma japonicum Egg Cards", "dosage": "50,000 eggs (2.5 cc) / hectare", "prep": "Pin bio-control cards under leaf tips 30 days after transplanting."},
            {"name": "Neem Cake Basal Application", "dosage": "100 kg / acre", "prep": "Incorporate into soil during final puddling to deter borer larvae."},
            {"name": "Pheromone Traps (Scirpolure)", "dosage": "5 traps / acre", "prep": "Monitor moth activity and trap adult males."}
        ],
        "chemical_fallback": {
            "name": "Cartap Hydrochloride 4% GR",
            "dosage": "7.5 kg / acre",
            "phi_days": 21,
            "precaution": "Maintain shallow standing water (2–3 cm) during granular application."
        }
    }
}

# Sidebar: Soil Health Card Parameters & Presets
st.sidebar.header("📋 1. Soil Health Card Inputs")
preset = st.sidebar.selectbox(
    "Load Sample Tumakuru Soil Profile:",
    [
        "Custom Input",
        "Hirehalli Semi-Arid Plot (Low Organic Carbon)",
        "Hebbur Acidic Red Soil Plot",
        "Healthy Balanced Organic Farm"
    ]
)

if preset == "Hirehalli Semi-Arid Plot (Low Organic Carbon)":
    def_ph, def_oc, def_ec, def_n, def_p, def_k = 7.2, 0.38, 0.45, 210, 16, 185
elif preset == "Hebbur Acidic Red Soil Plot":
    def_ph, def_oc, def_ec, def_n, def_p, def_k = 5.2, 0.46, 0.32, 195, 14, 150
elif preset == "Healthy Balanced Organic Farm":
    def_ph, def_oc, def_ec, def_n, def_p, def_k = 6.7, 0.78, 0.40, 295, 28, 240
else:
    def_ph, def_oc, def_ec, def_n, def_p, def_k = 6.8, 0.45, 0.42, 230, 18, 190

ph = st.sidebar.slider("Soil pH (Neutral: 6.5 - 7.5)", 4.0, 9.5, def_ph, 0.1)
oc = st.sidebar.slider("Organic Carbon % (Optimal: > 0.50%)", 0.10, 1.50, def_oc, 0.02)
ec = st.sidebar.number_input("Electrical Conductivity - EC (dS/m)", 0.05, 4.00, def_ec, 0.05)

st.sidebar.subheader("Macronutrients (kg/ha)")
nitrogen = st.sidebar.number_input("Available Nitrogen (N)", 50, 600, def_n, 5)
phosphorus = st.sidebar.number_input("Available Phosphorus (P)", 5, 100, def_p, 1)
potassium = st.sidebar.number_input("Available Potassium (K)", 50, 500, def_k, 5)

# Main Panel: Crop & Pest Selection
col1, col2, col3 = st.columns([1.2, 1.4, 1])

with col1:
    crops = sorted(list(set(k[0] for k in CROP_PEST_DB.keys())))
    selected_crop = st.selectbox("🌾 Select Crop", crops)

with col2:
    pests = [k[1] for k in CROP_PEST_DB.keys() if k[0] == selected_crop]
    selected_pest = st.selectbox("🐛 Observed Pest / Disease", pests)

with col3:
    severity = st.selectbox(
        "⚠️ Infestation Severity",
        ["Low (Early Symptoms)", "Moderate (Below ETL)", "High (Exceeds ETL)"]
    )

st.divider()

# Evaluate Soil Health Status
soil_alerts = []
soil_amendments = []
soil_score = 100

if oc < 0.50:
    soil_alerts.append(f"**Low Organic Carbon ({oc:.2f}%):** Below the 0.50% minimum threshold observed in Tumakuru dryland soils.")
    soil_amendments.append("Apply **2–3 tons/acre of well-decomposed Vermicompost** or Farmyard Manure (FYM) enriched with *Trichoderma*.")
    soil_score -= 25

if ph < 5.5:
    soil_alerts.append(f"**Acidic Soil (pH {ph:.1f}):** Reduces phosphorus availability and microbial activity.")
    soil_amendments.append("Apply **Agricultural Lime (200–300 kg/acre)** based on buffer pH before sowing.")
    soil_score -= 20
elif ph > 8.2:
    soil_alerts.append(f"**Alkaline Soil (pH {ph:.1f}):** Risk of micronutrient lockup; avoid alkaline chemical sprays.")
    soil_amendments.append("Apply **Gypsum (250 kg/acre)** along with green leaf mulching to improve soil structure.")
    soil_score -= 20

if ec > 1.0:
    soil_alerts.append(f"**Elevated Salinity (EC {ec:.2f} dS/m):** High soluble salts can stress roots.")
    soil_amendments.append("Leach salts with good-quality irrigation water and incorporate organic mulch.")
    soil_score -= 15

if nitrogen < 240:
    soil_amendments.append(f"**Low Nitrogen ({nitrogen} kg/ha):** Supplement with **Neem Cake (100 kg/acre)** or *Azospirillum* bio-fertilizer.")
    soil_score -= 10
if phosphorus < 20:
    soil_amendments.append(f"**Low Phosphorus ({phosphorus} kg/ha):** Apply **Phosphate Solubilizing Bacteria (PSB) @ 2 kg/acre** with compost.")
    soil_score -= 10

soil_score = max(soil_score, 20)

# Display Top Summary Metrics
m1, m2, m3, m4 = st.columns(4)
m1.metric("Soil Health Index", f"{soil_score}/100", "Needs Organic Matter" if oc < 0.5 else "Healthy")
m2.metric("Soil pH", f"{ph:.1f}", "Optimal" if 6.0 <= ph <= 7.8 else "Imbalanced")
m3.metric("Organic Carbon", f"{oc:.2f}%", "Low (<0.5%)" if oc < 0.5 else "Adequate")
m4.metric("Recommended Mode", "Organic IPM" if "High" not in severity else "IPM + Regulated Fallback")

# Two-Column Output Layout
left_col, right_col = st.columns([1, 1.3])

with left_col:
    st.subheader("🧪 Soil Health & Amendment Plan")
    if soil_alerts:
        for alert in soil_alerts:
            st.warning(alert)
    else:
        st.success("✅ Soil pH, Organic Carbon, and EC are within healthy agronomic ranges.")

    if soil_amendments:
        st.markdown("**Recommended Organic Soil Amendments:**")
        for item in soil_amendments:
            st.markdown(f"- {item}")
    else:
        st.info("Maintain soil microbiome with seasonal green manuring or Jeevamruta drenching.")

    # Nutrient Bar Chart
    nutrient_df = pd.DataFrame({
        "Nutrient": ["Nitrogen (N)", "Phosphorus (P)", "Potassium (K)"],
        "Current (kg/ha)": [nitrogen, phosphorus, potassium],
        "Target Baseline (kg/ha)": [280, 25, 220]
    }).set_index("Nutrient")
    st.bar_chart(nutrient_df)

with right_col:
    entry = CROP_PEST_DB[(selected_crop, selected_pest)]
    st.subheader(f"🌿 Organic Alternatives for {selected_crop} ({selected_pest})")
    st.caption(f"**Economic Threshold Level (ETL):** {entry['etl_threshold']}")

    for idx, org in enumerate(entry["organic_remedies"], start=1):
        with st.container(border=True):
            st.markdown(f"**Option {idx}: {org['name']}** — `{org['dosage']}`")
            st.write(org["prep"])

    st.subheader("🛡️ Chemical Pesticide Safety Gate")
    chem = entry["chemical_fallback"]
    if "High" in severity:
        st.error(f"⚠️ **Infestation Exceeds ETL — Regulated Chemical Fallback Unlocked**")
        st.markdown(f"""
        - **Approved Chemical:** {chem['name']}
        - **CIBRC Recommended Dosage:** `{chem['dosage']}`
        - **Mandatory Pre-Harvest Interval (PHI):** Wait at least **{chem['phi_days']} days** before harvesting produce.
        - **Safety Precaution:** {chem['precaution']}
        """)
    else:
        st.success("✅ **Chemical Spray Blocked (Below Economic Threshold Level)**")
        st.write(
            "Current pest severity does not justify synthetic chemical spraying. "
            "Follow the organic IPM remedies above to protect soil microbes, pollinators, and reduce input cost."
        )

# Footer
st.divider()
st.caption(
    "Developed by Team BioGraud AI (Chethana D, Chandana G, Deepak M, Umesh S) | "
    "Dept. of Data Science & Information Science, SSSE Tumakuru | Validated with ICAR-KVK Hirehalli Field Observations."
)
