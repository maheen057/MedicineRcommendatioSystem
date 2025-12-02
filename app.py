from flask import Flask, request, render_template
import pandas as pd
import os

print("=== Medicine Recommendation System ===")
print("Starting Rule-Based Version...")

app = Flask(__name__)

# Load datasets
try:
    print("Loading datasets...")
    precautions = pd.read_csv("datasets/precautions_df.csv")
    description = pd.read_csv("datasets/description.csv")
    medications = pd.read_csv('datasets/medications.csv')
    diets = pd.read_csv("datasets/diets.csv")
    workout = pd.read_csv("datasets/workout_df.csv")
    print("✅ All datasets loaded successfully!")
except Exception as e:
    print(f"❌ Error loading datasets: {e}")
    exit(1)

# Enhanced symptom to disease mapping
symptom_patterns = {
    'itching,skin_rash,nodal_skin_eruptions': 'Fungal infection',
    'continuous_sneezing,shivering,chills': 'Common Cold',
    'headache,nausea,vomiting,blurred_vision': 'Migraine',
    'fever,cough,breathlessness,chest_pain': 'Pneumonia',
    'joint_pain,swelling_joints,muscle_pain': 'Arthritis',
    'fatigue,weight_gain,cold_hands_and_feets': 'Hypothyroidism',
    'abdominal_pain,vomiting,diarrhoea': 'Gastroenteritis',
    'chest_pain,breathlessness,sweating': 'Heart attack',
    'fever,headache,muscle_pain,chills': 'Malaria',
    'fever,headache,vomiting,skin_rash': 'Dengue',
    'fever,cough,headache,runny_nose': 'Common Cold',
    'headache,dizziness,blurred_vision': 'Migraine',
    'stomach_pain,indigestion,acidity': 'GERD',
    'high_fever,headache,stiff_neck': 'Meningitis',
    'frequent_urination,excessive_thirst': 'Diabetes',
    'shortness_of_breath,wheezing': 'Bronchial Asthma'
}

def helper(dis):
    try:
        desc = description[description['Disease'] == dis]['Description']
        desc = " ".join([w for w in desc])
    except:
        desc = f"Comprehensive information about {dis}. Please consult a healthcare professional for accurate diagnosis and treatment."
    
    try:
        pre = precautions[precautions['Disease'] == dis][['Precaution_1', 'Precaution_2', 'Precaution_3', 'Precaution_4']]
        pre = [col for col in pre.values]
    except:
        pre = [['Get adequate rest', 'Stay hydrated', 'Consult healthcare provider', 'Follow medical advice']]
    
    try:
        med = medications[medications['Disease'] == dis]['Medication']
        med = [med for med in med.values]
    except:
        med = ['Consult doctor for proper medication and dosage']
    
    try:
        die = diets[diets['Disease'] == dis]['Diet']
        die = [die for die in die.values]
    except:
        die = ['Balanced nutritious diet', 'Plenty of fluids', 'Fresh fruits and vegetables']
    
    try:
        wrkout = workout[workout['disease'] == dis]['workout']
    except:
        wrkout = ['Light exercise as tolerated', 'Walking', 'Breathing exercises']
    
    return desc, pre, med, die, wrkout

def predict_disease(symptoms_list):
    symptoms_key = ','.join(sorted(symptoms_list))
    
    # Exact match
    if symptoms_key in symptom_patterns:
        return symptom_patterns[symptoms_key]
    
    # Find best match based on number of matching symptoms
    best_match = None
    best_score = 0
    
    for pattern, disease in symptom_patterns.items():
        pattern_symptoms = pattern.split(',')
        matches = sum(1 for symptom in symptoms_list if symptom in pattern_symptoms)
        
        if matches > best_score:
            best_score = matches
            best_match = disease
    
    # Return best match if we have at least 2 matching symptoms
    if best_score >= 2:
        return best_match
    
    return 'Common Cold'  # Default for minor symptoms

@app.route("/")
def index():
    return render_template("index.html")

@app.route('/predict', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        symptoms = request.form.get('symptoms', '').strip()
        
        if not symptoms or symptoms.lower() == 'symptoms':
            return render_template('index.html', message="⚠️ Please enter symptoms (comma-separated)")
        
        try:
            user_symptoms = [s.strip().lower() for s in symptoms.split(',')]
            predicted_disease = predict_disease(user_symptoms)
            
            dis_des, precautions_list, medications_list, rec_diet, workout_list = helper(predicted_disease)
            
            my_precautions = []
            for i in precautions_list[0]:
                my_precautions.append(i)
            
            return render_template('index.html', 
                                 predicted_disease=predicted_disease,
                                 dis_des=dis_des,
                                 my_precautions=my_precautions,
                                 medications=medications_list,
                                 my_diet=rec_diet,
                                 workout=workout_list)
            
        except Exception as e:
            return render_template('index.html', message=f"❌ Error: {str(e)}")
    
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template("about.html")

@app.route('/contact')
def contact():
    return render_template("contact.html")

@app.route('/developer')
def developer():
    return render_template("developer.html")

@app.route('/blog')
def blog():
    return render_template("blog.html")

@app.route('/symptoms')
def symptoms_list():
    """Show available symptoms"""
    common_symptoms = [
        'fever', 'cough', 'headache', 'fatigue', 'nausea', 'vomiting',
        'abdominal_pain', 'chest_pain', 'joint_pain', 'skin_rash', 'itching',
        'breathlessness', 'dizziness', 'diarrhoea', 'constipation'
    ]
    return f"<h3>Common Symptoms:</h3><p>{', '.join(common_symptoms)}</p>"

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    print(f"🚀 Medicine Recommendation System starting on port {port}")
    print("💡 Try these symptom combinations:")
    print("   - fever,cough,headache")
    print("   - itching,skin_rash")
    print("   - headache,nausea")
    print("   - joint_pain,swelling_joints")
    print("   - chest_pain,breathlessness")
    print("📝 Visit /symptoms to see available symptoms")
    app.run(host='0.0.0.0', port=port, debug=True)
