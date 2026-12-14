"""All website content lives here. Edit this file, run `python build.py`, push to GitHub."""

SITE = {
    "name": "careN Diagnostics",
    "tagline": "Lab • Accurate • Reliable • Trusted",
    "phone_display": "+91 9258999485",
    "phone_tel": "+919258999485",
    "whatsapp": "919258999485",             # country code + number, no "+" or spaces
    "email": "info@carendiagnostics.com",
    "website": "www.truecarediagnostics.com",
    "address": "93/2, Shakhumbhari Plaza, Baghpat Road, Meerut, Uttar Pradesh 250002",
    "hours": "8:00 AM – 8:00 PM",
    "hours_short": "8 AM – 8 PM",
    "open_from": 8, "open_to": 20,           # 24-hour clock, used for appointment time slots
    "effective": "Oct 2025",
    "report_time": "24–48 hours",
    "home_fee": 100,
    "report_url": "",                        # paste your online-report link to show an "Online Report" button
    "social": {"facebook": "", "instagram": "", "linkedin": ""},   # paste profile links to show icons
}

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

NOTE = "Preparation can vary by patient. Please confirm with the lab when you book."

TESTS = [
    {"id": "cbc", "name": "CBC (Complete Blood Count)", "price": 350, "icon": "🩸", "cat": "vitamins",
     "pre": "No special preparation usually needed.",
     "desc": "Counts red cells, white cells and platelets and measures haemoglobin. It is a common first test to check for anaemia, infection and general health."},
    {"id": "fbs", "name": "Blood Sugar – Fasting (FBS)", "price": 150, "icon": "💧", "cat": "diabetes",
     "pre": "8–10 hours of fasting. Water is allowed.",
     "desc": "Measures glucose in your blood after an overnight fast. Used to screen for and monitor diabetes and pre-diabetes."},
    {"id": "ppbs", "name": "Blood Sugar – Postprandial (PPBS)", "price": 150, "icon": "💧", "cat": "diabetes",
     "pre": "Sample is taken about 2 hours after a meal.",
     "desc": "Shows how well your body handles sugar after eating. Often done together with the fasting sugar test."},
    {"id": "hba1c", "name": "HbA1c (Glycosylated Haemoglobin)", "price": 450, "icon": "🩸", "cat": "diabetes",
     "pre": "Fasting is usually not required.",
     "desc": "Reflects your average blood sugar over roughly the last three months. Helpful for diagnosing and tracking diabetes."},
    {"id": "lipid", "name": "Lipid Profile", "includes": "Total Cholesterol, HDL, LDL, Triglycerides", "price": 800, "icon": "🧪", "cat": "heart",
     "pre": "9–12 hours of fasting. Water is allowed.",
     "desc": "Measures the fats in your blood. It helps assess heart and blood-vessel health and guides diet and treatment decisions."},
    {"id": "lft", "name": "Liver Function Test (LFT)", "price": 700, "icon": "🟣", "cat": "liver",
     "pre": "Fasting for 8–10 hours is often advised.",
     "desc": "A group of tests that show how well your liver is working, including enzymes, bilirubin and proteins."},
    {"id": "kft", "name": "Kidney Function Test (KFT)", "price": 700, "icon": "🫘", "cat": "kidney",
     "pre": "Fasting is often advised. Stay well hydrated.",
     "desc": "Checks substances such as creatinine, urea and uric acid to see how well your kidneys filter waste."},
    {"id": "thy", "name": "Thyroid Profile (T3, T4, TSH)", "price": 600, "icon": "🦋", "cat": "thyroid",
     "pre": "Usually no fasting. Tell us about any thyroid medicine you take.",
     "desc": "Measures thyroid hormones and TSH to check whether your thyroid is underactive or overactive."},
    {"id": "b12", "name": "Vitamin B12", "price": 900, "icon": "💊", "cat": "vitamins",
     "pre": "Fasting for 8–10 hours is often advised.",
     "desc": "Checks your B12 level. Low levels can cause tiredness, tingling in hands and feet, and anaemia."},
    {"id": "vd", "name": "Vitamin D (25-OH Vitamin D)", "price": 1000, "icon": "☀️", "cat": "vitamins",
     "pre": "Fasting is usually not required.",
     "desc": "Shows whether you have enough vitamin D, which supports bones, muscles and immunity."},
    {"id": "iron", "name": "Iron Profile", "includes": "Iron, TIBC, Ferritin", "price": 650, "icon": "💊", "cat": "vitamins",
     "pre": "Fasting for 8–12 hours. A morning sample is preferred.",
     "desc": "Looks at iron in the blood, its carrying capacity and stored iron (ferritin). Useful when anaemia is suspected."},
    {"id": "crp", "name": "CRP (C-Reactive Protein)", "price": 400, "icon": "CRP", "text": True, "cat": "joints",
     "pre": "No special preparation usually needed.",
     "desc": "A marker that rises with inflammation or infection in the body. Often used to monitor conditions such as arthritis."},
    {"id": "esr", "name": "ESR (Erythrocyte Sedimentation Rate)", "price": 500, "icon": "ESR", "text": True, "cat": "joints",
     "pre": "No special preparation usually needed.",
     "desc": "A general test for inflammation. Doctors use it along with other tests to track infections and inflammatory conditions."},
]

CATEGORIES = [
    {"id": "heart", "name": "Heart", "icon": "❤️", "blurb": "Check cholesterol and inflammation markers that matter for heart health."},
    {"id": "kidney", "name": "Kidney", "icon": "🫘", "blurb": "See how well your kidneys are filtering waste from your blood."},
    {"id": "liver", "name": "Liver", "icon": "🟣", "blurb": "Check liver enzymes and proteins to understand liver health."},
    {"id": "thyroid", "name": "Thyroid", "icon": "🦋", "blurb": "Find out if your thyroid hormones are in the healthy range."},
    {"id": "diabetes", "name": "Diabetes", "icon": "💧", "blurb": "Screen for and monitor blood sugar with fasting, post-meal and HbA1c tests."},
    {"id": "vitamins", "name": "Vitamins & Anaemia", "icon": "☀️", "blurb": "Check vitamin levels, iron stores and your blood count."},
    {"id": "joints", "name": "Joints & Inflammation", "icon": "🦴", "blurb": "Inflammation markers often used to follow joint and infection-related conditions."},
]
# heart also lists CRP, since it is an inflammation marker doctors use in heart checks
EXTRA = {"heart": ["crp"]}

POPULAR = ["cbc", "kft", "lipid", "lft", "thy"]

_BASIC = ["cbc", "fbs", "lft", "kft", "lipid"]
PACKAGES = [
    {"id": "basic", "name": "Basic Health Checkup", "icon": "🩺", "price": 1200, "includes": _BASIC,
     "for": "A good yearly starting point for most adults."},
    {"id": "full", "name": "Full Body Checkup", "icon": "🧬", "price": 2400, "best": True,
     "includes": _BASIC + ["hba1c", "thy", "b12", "vd"],
     "for": "Everything in Basic plus diabetes, thyroid and vitamin checks."},
]
