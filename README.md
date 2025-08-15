# 🏥 Healthcare Patient Management Dashboard

A modern, user-friendly web application for managing patient records with a clean interface and powerful features.

![Healthcare Dashboard](https://img.shields.io/badge/Status-Active-brightgreen) ![Python](https://img.shields.io/badge/Python-3.8+-blue) ![Flask](https://img.shields.io/badge/Flask-Web%20App-green)

## 🌟 What This Does

This is a **patient management system** that healthcare professionals can use to:
- **View all patients** in an organized table
- **Add new patients** with their medical information
- **Edit existing patient records** 
- **Delete patient records** when needed
- **Search and filter** patients by name, condition, doctor, etc.
- **Switch between light and dark themes** for comfortable viewing

## ✨ Key Features

### 📊 **Patient Management**
- Add, edit, and delete patient records
- All changes are **permanently saved** - data persists even after restarting
- Professional table view with easy-to-use buttons

### 🔍 **Smart Search & Filtering**
- Search patients by any field (name, condition, doctor, etc.)
- Filter by specific conditions, doctors, or gender
- Real-time results with highlighted search terms

### 🎨 **Modern Interface**
- **Light/Dark Mode Toggle** - Click the 💡/🌙 button in top-right corner
- Mobile-friendly responsive design
- Clean, professional healthcare-themed styling
- Easy-to-read forms and tables

### 💾 **Data Persistence**
- All patient data is automatically saved to files
- Add 10 patients, restart the app → all 10 are still there
- No data loss between sessions

## 🚀 How to Run This

### Simple Setup (3 steps):

1. **Download the code**
   ```bash
   git clone https://github.com/jyeshun/Healthcare-Patient-Management-Dashboard.git
   cd health_dashboard
   ```

2. **Install requirements**
   ```bash
   pip install flask pandas
   ```

3. **Start the app**
   ```bash
   python app.py
   ```

4. **Open in browser**: Go to `http://localhost:5001`

That's it! The app is now running.

## 📱 How to Use

### Adding Patients
1. Click "Add New Patient" section to expand the form
2. Fill in patient details (name, age, condition, doctor, etc.)
3. Click "Add Patient" - the patient is immediately saved

### Managing Patients
- **Edit**: Click the yellow "Edit" button next to any patient
- **Delete**: Click the red "Delete" button to remove a patient
- **Search**: Type in the search box to find specific patients
- **Filter**: Use the dropdown menus to filter by condition, doctor, or gender

### Theme Switching
- Click the 💡 (light bulb) icon for light mode
- Click the 🌙 (moon) icon for dark mode
- Your preference is remembered

## 🛠️ Technical Details

**Built With:**
- **Python & Flask** - Web framework
- **Pandas** - Data management
- **Bootstrap** - Responsive design
- **HTML/CSS/JavaScript** - Frontend

**Data Storage:**
- Patient data stored in CSV files
- Automatic backup of all changes
- No database required - simple file-based storage

## 📁 Project Structure

```
health_dashboard/
├── app.py                 # Main application
├── requirements.txt       # Dependencies
├── data/                  # Patient data files
│   ├── patients_source1.csv
│   └── patients_source2.csv
├── templates/             # Web pages
│   └── index.html
├── static/               # Styling
│   └── style.css
└── README.md            # This file
```

## 🎯 Perfect For

- **Healthcare Professionals** managing patient records
- **Students** learning web development
- **Developers** looking for a clean Flask example
- **Anyone** needing a simple data management interface

## 🔒 Important Notes

- This is designed for **development/demo purposes**
- For production use, add user authentication and a proper database
- All patient data in the demo is fictional

## 🤝 Contributing

Feel free to:
- Report bugs or suggest features
- Fork the project and make improvements
- Submit pull requests

## 📄 License

This project is open source and available under the MIT License.

---

**Made for better healthcare data management**

*A simple, powerful tool that makes patient record management easy and efficient.*
