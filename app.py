from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
import pandas as pd
import os
import json
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'healthcare-dashboard-secret-key'

def load_all_data():
    """Load and merge patient data from CSV sources"""
    try:
        df1 = pd.read_csv(os.path.join("data", "patients_source1.csv"))
        df2 = pd.read_csv(os.path.join("data", "patients_source2.csv"))
        merged_df = pd.merge(df1, df2, on="patient_id", how="outer")
        return merged_df
    except Exception as e:
        print(f"Error loading data: {e}")
        return pd.DataFrame()

def save_patient_data(df):
    """Save patient data back to CSV files"""
    try:
        # Split the data back into the two CSV structures
        basic_columns = ['patient_id', 'first_name', 'last_name', 'age', 'gender', 'phone']
        medical_columns = ['patient_id', 'condition', 'last_visit', 'doctor', 'insurance']
        
        # Save basic info to patients_source1.csv
        df_basic = df[basic_columns].copy()
        df_basic.to_csv(os.path.join("data", "patients_source1.csv"), index=False)
        
        # Save medical info to patients_source2.csv
        df_medical = df[medical_columns].copy()
        df_medical.to_csv(os.path.join("data", "patients_source2.csv"), index=False)
        
        return True
    except Exception as e:
        print(f"Error saving data: {e}")
        return False

def get_filter_options():
    """Get unique values for filter dropdowns"""
    df = load_all_data()
    if df.empty:
        return {}
    
    return {
        'conditions': sorted(df['condition'].dropna().unique().tolist()),
        'doctors': sorted(df['doctor'].dropna().unique().tolist()),
        'genders': sorted(df['gender'].dropna().unique().tolist()),
        'insurances': sorted(df['insurance'].dropna().unique().tolist()) if 'insurance' in df.columns else []
    }

@app.route("/", methods=["GET", "POST"])
def index():
    """Main route for the healthcare dashboard"""
    data = None
    search_query = ""
    filter_condition = ""
    filter_doctor = ""
    filter_gender = ""
    
    if request.method == "POST":
        search_query = request.form.get("search", "").strip()
        filter_condition = request.form.get("filter_condition", "")
        filter_doctor = request.form.get("filter_doctor", "")
        filter_gender = request.form.get("filter_gender", "")
        
        df = load_all_data()
        
        if not df.empty:
            # Apply filters
            if filter_condition:
                df = df[df['condition'] == filter_condition]
            if filter_doctor:
                df = df[df['doctor'] == filter_doctor]
            if filter_gender:
                df = df[df['gender'] == filter_gender]
            
            # Apply search
            if search_query:
                mask = df.astype(str).apply(
                    lambda x: x.str.lower().str.contains(search_query.lower(), na=False)
                ).any(axis=1)
                df = df[mask]
            
            data = df
        else:
            data = df
    else:
        data = load_all_data()
    
    if not data.empty:
        data_copy = data.copy()
        
        # Replace NaN values with empty strings for displaying purposes
        data_copy = data_copy.fillna('')
        
        data_copy['Manage'] = data_copy.apply(lambda row: 
            f'<div class="action-buttons"><button class="btn btn-warning btn-sm" onclick="editPatient({row["patient_id"]})"><i class="fas fa-edit"></i> Edit</button> <button class="btn btn-danger btn-sm" onclick="deletePatient({row["patient_id"]})"><i class="fas fa-trash"></i> Delete</button></div>', axis=1)
        
        table_html = data_copy.to_html(
            classes='table table-striped table-hover', 
            index=False,
            escape=False,
            table_id='patients-table'
        )
    else:
        table_html = "<p class='text-muted'>No patient data found.</p>"
    
    filter_options = get_filter_options()
    
    return render_template(
        "index.html", 
        table=table_html, 
        search_query=search_query,
        filter_condition=filter_condition,
        filter_doctor=filter_doctor,
        filter_gender=filter_gender,
        filter_options=filter_options,
        total_patients=len(data) if not data.empty else 0
    )

@app.route("/add_patient", methods=["POST"])
def add_patient():
    """Add a new patient"""
    try:
        df = load_all_data()
        
        # Get the highest patient_id and increment
        if not df.empty:
            max_id = df['patient_id'].max()
            new_id = max_id + 1
        else:
            new_id = 106 
        
        # Create new patient record
        new_patient = pd.DataFrame([{
            'patient_id': int(new_id),
            'first_name': request.form.get('first_name'),
            'last_name': request.form.get('last_name'),
            'age': int(request.form.get('age')),
            'gender': request.form.get('gender'),
            'phone': request.form.get('phone'),
            'condition': request.form.get('condition'),
            'last_visit': request.form.get('last_visit'),
            'doctor': request.form.get('doctor'),
            'insurance': request.form.get('insurance', '')
        }])
        
        # Add to existing data
        updated_df = pd.concat([df, new_patient], ignore_index=True)
        
        # Save to CSV files
        if save_patient_data(updated_df):
            flash('Patient added successfully!', 'success')
        else:
            flash('Error saving patient data!', 'danger')
            
    except Exception as e:
        flash(f'Error adding patient: {str(e)}', 'danger')
    
    return redirect(url_for('index'))

@app.route("/edit_patient/<int:patient_id>", methods=["POST"])
def edit_patient(patient_id):
    """Edit an existing patient"""
    try:
        df = load_all_data()
        
        # Find the patient to edit
        patient_index = df[df['patient_id'] == patient_id].index
        if len(patient_index) == 0:
            flash('Patient not found!', 'danger')
            return redirect(url_for('index'))
        
        # Update the patient data
        idx = patient_index[0]
        df.loc[idx, 'first_name'] = request.form.get('first_name')
        df.loc[idx, 'last_name'] = request.form.get('last_name')
        df.loc[idx, 'age'] = int(request.form.get('age'))
        df.loc[idx, 'gender'] = request.form.get('gender')
        df.loc[idx, 'phone'] = request.form.get('phone')
        df.loc[idx, 'condition'] = request.form.get('condition')
        df.loc[idx, 'last_visit'] = request.form.get('last_visit')
        df.loc[idx, 'doctor'] = request.form.get('doctor')
        df.loc[idx, 'insurance'] = request.form.get('insurance', '')
        
        # Save to CSV files
        if save_patient_data(df):
            flash('Patient updated successfully!', 'success')
        else:
            flash('Error saving patient data!', 'danger')
            
    except Exception as e:
        flash(f'Error updating patient: {str(e)}', 'danger')
    
    return redirect(url_for('index'))

@app.route("/delete_patient/<int:patient_id>", methods=["POST"])
def delete_patient(patient_id):
    """Delete a patient"""
    try:
        df = load_all_data()
        
        # Find the patient to delete
        patient_exists = df[df['patient_id'] == patient_id].shape[0] > 0
        if not patient_exists:
            flash('Patient not found!', 'danger')
            return redirect(url_for('index'))
        
        # Remove the patient from the dataframe
        df = df[df['patient_id'] != patient_id]
        
        # Save the updated data
        if save_patient_data(df):
            flash('Patient deleted successfully!', 'success')
        else:
            flash('Error deleting patient!', 'danger')
            
    except Exception as e:
        flash(f'Error deleting patient: {str(e)}', 'danger')
    
    return redirect(url_for('index'))

@app.route("/get_patient/<int:patient_id>")
def get_patient(patient_id):
    """Get patient data for editing"""
    try:
        df = load_all_data()
    
        patient_data = df[df['patient_id'] == patient_id]
        if patient_data.empty:
            return jsonify({'error': 'Patient not found'}), 404
        
        patient_dict = patient_data.iloc[0].to_dict()
        
        # Handle NaN values by converting them to empty strings
        for key, value in patient_dict.items():
            if pd.isna(value):
                patient_dict[key] = ''
        
        return jsonify(patient_dict)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route("/health")
def health_check():
    """Simple health check endpoint"""
    return {"status": "healthy", "message": "Healthcare Dashboard is running"}

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5001)
