# 🌾 Food Scarcity Prediction System for India

An AI-powered web application that predicts food scarcity or surplus in different Indian regions based on agricultural and demographic data. The system provides comprehensive health and nutrition features including BMI calculator and nutrition guide.

![Food Scarcity Prediction](scarcity.png)

## 📋 Table of Contents
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [How to Run](#how-to-run)
- [Usage](#usage)
- [API Endpoints](#api-endpoints)
- [Screenshots](#screenshots)
- [Contributing](#contributing)
- [License](#license)

## ✨ Features

### 🔮 Food Scarcity Prediction
- **Regional Analysis**: Covers 36 Indian states/territories
- **Crop Coverage**: Supports 37 major crops including Rice, Wheat, Maize, Pulses, etc.
- **Multi-factor Prediction**: Analyzes population, rainfall, temperature, and production data
- **Visual Results**: Generates gauge plots and detailed recommendations
- **Scarcity Levels**: 
  - Severe Scarcity
  - Moderate Scarcity
  - Slight Scarcity
  - Balanced
  - Slight Surplus
  - Moderate Surplus
  - Large Surplus

### ⚖️ BMI Calculator
- Calculate Body Mass Index
- Health category classification
- Visual feedback with typing animations
- Responsive design

### 🥗 Nutrition Guide
- Comprehensive nutritional information
- Food categories and recommendations
- Dietary guidelines
- Interactive interface

### 🤖 AI Chatbot
- Interactive assistance
- Query resolution
- User guidance

## 🛠️ Tech Stack

### Backend
- **Flask** - Python web framework
- **NumPy** - Numerical computations
- **Matplotlib** - Data visualization
- **Pandas** - Data manipulation
- **Seaborn** - Statistical visualizations

### Frontend
- **HTML5** - Structure
- **CSS3** - Styling
- **JavaScript** - Interactivity
- **Bootstrap** - Responsive design
- **Tailwind CSS** - Utility-first CSS

### Machine Learning
- Linear Regression
- Random Forest
- Gradient Boosting
- XGBoost

## 📁 Project Structure

```
demo min/
├── final/                      # Main Flask application
│   ├── app.py                 # Main Flask app with prediction logic
│   ├── app_routes.py          # Route handlers
│   ├── requirements.txt       # Python dependencies
│   ├── templates/             # Flask templates
│   │   ├── index.html        # Home page
│   │   ├── prediction.html   # Prediction form
│   │   └── results.html      # Results display
│   └── static/               # Static assets
│       ├── css/
│       ├── js/
│       └── images/
├── home.html                  # Landing page
├── bmi.html                   # BMI calculator
├── nutrition.html             # Nutrition guide
├── redirect.html              # Redirect to Flask app
├── style.css                  # Main stylesheet
├── script.js                  # Main JavaScript
├── food_scarcity_dataset.csv # Dataset
├── plots/                     # Generated visualizations
├── models/                    # ML models (if saved)
└── README.md                  # This file
```

## 🚀 Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)
- Git

### Step 1: Clone the Repository
```bash
git clone https://github.com/CHINTALAVIVEK1/Aicte-task1.git
cd Aicte-task1/demo min
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux/Mac
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Dependencies
```bash
cd final
pip install -r requirements.txt
```

## 🎯 How to Run

### Method 1: Run Flask Application Only
```bash
# Navigate to the final directory
cd final

# Run the Flask app
python app.py
```

The Flask app will start at: **http://127.0.0.1:5000**

### Method 2: Run Full Project with All Features

1. **Start the Flask Backend**
   ```bash
   cd final
   python app.py
   ```
   Keep this terminal running.

2. **Open the Home Page**
   - Open `home.html` in your web browser
   - Or navigate to: `file:///C:/path/to/demo%20min/home.html`

3. **Navigate Through Features**
   - Click **"Predict"** → Food Scarcity Prediction (Flask app)
   - Click **"BMI"** → BMI Calculator
   - Click **"Nutrition"** → Nutrition Guide

### Method 3: Using Python HTTP Server (Alternative)
```bash
# In the demo min directory
python -m http.server 8000
```
Then open: **http://localhost:8000/home.html**

## 📖 Usage

### Food Scarcity Prediction

1. **Access the Prediction Page**
   - Navigate to http://127.0.0.1:5000
   - Or click "Predict" from home.html

2. **Enter Parameters**
   - **Region**: Select from 36 Indian states/territories
   - **Crop**: Choose from 37 major crops
   - **Year**: Select prediction year (2010-2030)
   - **Population**: Enter population in millions
   - **Rainfall**: Enter annual rainfall in mm
   - **Temperature**: Enter average temperature in °C

3. **View Results**
   - Scarcity level with color-coded gauge
   - Production vs. Consumption analysis
   - Balance/Deficit calculations
   - Actionable recommendations

### BMI Calculator

1. Open `bmi.html`
2. Enter your weight (kg) and height (cm)
3. Click "Calculate BMI"
4. View your BMI category and health status

### Nutrition Guide

1. Open `nutrition.html`
2. Browse through different food categories
3. View nutritional information and recommendations

## 🔌 API Endpoints

### Flask Routes

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Home page with prediction form |
| `/predict` | POST | Submit prediction request |
| `/home` | GET | Redirect to home.html |
| `/go_home` | GET | Serve go_home.html |

## 📊 Dataset Information

The system uses a synthetic dataset with:
- **50,000+ data points**
- **Time period**: 2010-2023
- **Features**: Region, Crop, Year, Population, Rainfall, Temperature, Production, Consumption
- **Target**: Scarcity Level

## 🖼️ Screenshots

### Home Page
Landing page with project overview and navigation

### Prediction Interface
User-friendly form for entering prediction parameters

### Results Dashboard
Visual representation of predictions with recommendations

### BMI Calculator
Interactive health tracking tool

### Nutrition Guide
Comprehensive nutritional information

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Authors

- **Chintala Vivek** - [CHINTALAVIVEK1](https://github.com/CHINTALAVIVEK1)

## 🙏 Acknowledgments

- AICTE for project guidance
- Indian agricultural data sources
- Open-source community for tools and libraries

## 📧 Contact

For questions or support, please contact:
- Email: chintalavivekedu@gmail.com
- GitHub: [@CHINTALAVIVEK1](https://github.com/CHINTALAVIVEK1)

---

**Made with ❤️ for better food security in India**

