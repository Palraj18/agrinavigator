# ===============================
# SUBSIDY TYPES (COMMON)
# ===============================

SUBSIDY_TYPES = [
    "Fertilizer",
    "Seed",
    "Irrigation",
    "Crop Insurance",
    "Credit / Loan",
    "Machinery & Equipment",
    "Income Support",
    "Soil & Sustainability",
    "Horticulture",
    "Livestock",
    "Infrastructure",
    "Marketing",
    "Organic Farming"
]

# ===============================
# CENTRAL GOVERNMENT SCHEMES
# (Department of Agriculture & Farmers Welfare)
# ===============================

CENTRAL_SCHEMES = [

    # ---- Income Support ----
    {
        "name": "PM-KISAN",
        "type": "Income Support",
        "description": "Provides ₹6,000 per year to eligible landholding farmer families in three equal installments through Direct Benefit Transfer (DBT).",
        "link": "https://pmkisan.gov.in"
    },
    {
        "name": "PM-Kisan MaanDhan Yojana (PM-KMY)",
        "type": "Income Support",
        "description": "A contributory pension scheme for small and marginal farmers providing ₹3,000 monthly pension after attaining 60 years of age.",
        "link": "https://www.myscheme.gov.in"
    },

    # ---- Crop Insurance ----
    {
        "name": "Pradhan Mantri Fasal Bima Yojana (PMFBY)",
        "type": "Crop Insurance",
        "description": "Provides comprehensive crop insurance coverage against natural calamities, pests, and diseases from pre-sowing to post-harvest stages.",
        "link": "https://pmfby.gov.in"
    },

    # ---- Credit / Loan ----
    {
        "name": "Kisan Credit Card (KCC)",
        "type": "Credit / Loan",
        "description": "Enables farmers to access short-term agricultural credit at subsidized interest rates for crop production and allied activities.",
        "link": "https://www.myscheme.gov.in"
    },
    {
        "name": "Modified Interest Subvention Scheme (MISS)",
        "type": "Credit / Loan",
        "description": "Provides crop loans up to ₹3 lakh at concessional interest rates, reducing effective interest to 4% for timely repayment.",
        "link": "https://www.myscheme.gov.in"
    },

    # ---- Irrigation ----
    {
        "name": "Pradhan Mantri Krishi Sinchayee Yojana (PMKSY)",
        "type": "Irrigation",
        "description": "Aims to improve irrigation infrastructure and enhance water-use efficiency under the vision of 'Har Khet Ko Pani'.",
        "link": "https://pmksy.gov.in"
    },
    {
        "name": "Per Drop More Crop (PDMC)",
        "type": "Irrigation",
        "description": "Promotes micro-irrigation systems such as drip and sprinkler irrigation to conserve water and increase farm productivity.",
        "link": "https://pmksy.gov.in"
    },
    {
        "name": "Micro Irrigation Fund (MIF)",
        "type": "Irrigation",
        "description": "Facilitates states to expand micro-irrigation coverage through low-interest loans provided by NABARD.",
        "link": "https://pmksy.gov.in"
    },

    # ---- Soil & Sustainability ----
    {
        "name": "Soil Health Card Scheme",
        "type": "Soil & Sustainability",
        "description": "Provides soil nutrient analysis and fertilizer recommendations to improve soil fertility and promote balanced nutrient use.",
        "link": "https://soilhealth.dac.gov.in"
    },
    {
        "name": "National Mission for Sustainable Agriculture (NMSA)",
        "type": "Soil & Sustainability",
        "description": "Promotes sustainable agriculture practices to address climate change impacts and enhance farmers’ resilience.",
        "link": "https://nmsa.dac.gov.in"
    },
    {
        "name": "Rainfed Area Development (RAD)",
        "type": "Soil & Sustainability",
        "description": "Encourages integrated farming systems in rainfed areas to improve farm income and reduce climate risks.",
        "link": "https://nmsa.dac.gov.in"
    },

    # ---- Infrastructure ----
    {
        "name": "Agriculture Infrastructure Fund (AIF)",
        "type": "Infrastructure",
        "description": "Supports post-harvest infrastructure and community farming assets through interest subvention and credit guarantee.",
        "link": "https://agriinfra.dac.gov.in"
    },
    {
        "name": "Rashtriya Krishi Vikas Yojana (RKVY)",
        "type": "Infrastructure",
        "description": "Provides financial support to states for agriculture and allied sector development based on local needs and priorities.",
        "link": "https://rkvy.nic.in"
    },

    # ---- Machinery & Equipment ----
    {
        "name": "Sub-Mission on Agricultural Mechanization (SMAM)",
        "type": "Machinery & Equipment",
        "description": "Promotes farm mechanization through subsidies, custom hiring centres, and modern agricultural machinery.",
        "link": "https://agrimachinery.nic.in"
    },
    {
        "name": "Namo Drone Didi",
        "type": "Machinery & Equipment",
        "description": "Provides agricultural drones to Women SHGs for spraying services, generating employment and improving farm efficiency.",
        "link": "https://www.myscheme.gov.in"
    },

    # ---- Seed ----
    {
        "name": "Sub-Mission on Seed and Planting Material (SMSP)",
        "type": "Seed",
        "description": "Ensures availability of quality certified seeds through strengthening the seed production and distribution system.",
        "link": "https://www.myscheme.gov.in"
    },

    # ---- Organic Farming ----
    {
        "name": "Paramparagat Krishi Vikas Yojana (PKVY)",
        "type": "Organic Farming",
        "description": "Promotes organic farming through cluster-based approach and provides financial assistance for chemical-free cultivation.",
        "link": "https://pgsindia-ncof.gov.in"
    },
    {
        "name": "MOVCDNER",
        "type": "Organic Farming",
        "description": "Develops certified organic farming clusters and value chains in North-Eastern states to connect farmers with markets.",
        "link": "https://movcdner.gov.in"
    },

    # ---- Horticulture ----
    {
        "name": "Mission for Integrated Development of Horticulture (MIDH)",
        "type": "Horticulture",
        "description": "Supports holistic growth of horticulture crops through production, post-harvest management, and marketing support.",
        "link": "https://midh.gov.in"
    },
    {
        "name": "National Bamboo Mission (NBM)",
        "type": "Horticulture",
        "description": "Promotes bamboo cultivation and value chain development to enhance farmer income and rural employment.",
        "link": "https://nbm.nic.in"
    },

    # ---- Marketing ----
    {
        "name": "Integrated Scheme for Agricultural Marketing (ISAM / e-NAM)",
        "type": "Marketing",
        "description": "Strengthens agricultural marketing infrastructure and enables transparent online trading through e-NAM.",
        "link": "https://www.enam.gov.in"
    },

    # ---- Livestock / Allied ----
    {
        "name": "National Beekeeping & Honey Mission (NBHM)",
        "type": "Livestock",
        "description": "Promotes scientific beekeeping to increase farmer income, enhance pollination, and strengthen the honey value chain.",
        "link": "https://nbhm.gov.in"
    },
]

STATE_PORTALS = {
    "Andhra Pradesh": "https://ysrkarshakabharosa.ap.gov.in",
    "Arunachal Pradesh": "https://agricoop.arunachal.gov.in",
    "Assam": "https://agrimachinery.assam.gov.in",
    "Bihar": "https://dbtagriculture.bihar.gov.in",
    "Chhattisgarh": "https://agriportal.cg.nic.in",
    "Goa": "https://agri.goa.gov.in",
    "Gujarat": "https://ikhedut.gujarat.gov.in",
    "Haryana": "https://agriharyana.gov.in",
    "Himachal Pradesh": "https://hpagrisnet.gov.in",
    "Jharkhand": "https://jsac.jharkhand.gov.in",
    "Karnataka": "https://fruits.karnataka.gov.in",
    "Kerala": "https://aims.kerala.gov.in",
    "Madhya Pradesh": "https://mpdbt.mp.gov.in",
    "Maharashtra": "https://mahadbt.maharashtra.gov.in",
    "Manipur": "https://manipuragriculture.gov.in",
    "Meghalaya": "https://megagriculture.gov.in",
    "Mizoram": "https://agriculture.mizoram.gov.in",
    "Nagaland": "https://agri.nagaland.gov.in",
    "Odisha": "https://krushak.odisha.gov.in",
    "Punjab": "https://agrimachinerypb.com",
    "Rajasthan": "https://rajkisan.rajasthan.gov.in",
    "Sikkim": "https://sikkimagriculture.gov.in",
    "Tamil Nadu": "https://www.tnagrisnet.tn.gov.in",
    "Telangana": "https://tsfruits.telangana.gov.in",
    "Tripura": "https://agri.tripura.gov.in",
    "Uttar Pradesh": "https://dbt.up.gov.in",
    "Uttarakhand": "https://agriculture.uk.gov.in",
    "West Bengal": "https://banglashree.gov.in",

    # Union Territories
    "Delhi": "https://delhi.gov.in",
    "Jammu & Kashmir": "https://agriculture.jk.gov.in",
    "Ladakh": "https://ladakh.nic.in",
    "Puducherry": "https://agri.py.gov.in",
    "Chandigarh": "https://chandigarh.gov.in",
    "Andaman & Nicobar": "https://andaman.gov.in",
    "Lakshadweep": "https://lakshadweep.gov.in",
    "Dadra & Nagar Haveli and Daman & Diu": "https://dddc.gov.in"
}
