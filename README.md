
# AI Interview Copilot

An AI-powered technical interview preparation platform that generates interview questions, evaluates candidate answers, and provides personalized feedback using Google Gemini.

##  Features

- AI-generated technical interview questions
- Beginner, Intermediate and Advanced difficulty levels
- Automated answer evaluation
- Scoring across relevance, accuracy, clarity and completeness
- Personalized strengths and improvement suggestions
- Improved sample answers
- Interview history stored using SQLite
- Performance analytics and charts
- Search, filter and sort interview history
- Export interview history to CSV
- Download individual interview reports as PDF

##  Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | User interface |
| Google Gemini API | AI question generation and evaluation |
| SQLite | Database |
| Pandas | Data processing |
| Plotly | Data visualization |
| ReportLab | PDF generation |

##  Project Structure

```text
AI-Interview-Copilot/
│
├── app.py
├── ai_engine.py
├── database.py
├── setup_db.py
├── report_generator.py
├── requirements.txt
├── .env.example
├── .gitignore
│
└── README.md
```

##  Installation

### 1. Clone the repository

```bash
git clone https://github.com/kumararnav08/AI-Interview-Copilot
cd AI-Interview-Copilot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```powershell
venv\Scripts\activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure your API key

Create a `.env` file in the project directory.

Add:

```env
GEMINI_API_KEY=your_actual_api_key
```

Never upload your real API key to GitHub.

### 6. Initialize the database

```bash
python setup_db.py
```

### 7. Run the application

```bash
python -m streamlit run app.py
```

## 📊 Application Modules

### Dashboard
Displays interview statistics, average scores, performance trends and role-wise analytics.

### Practice Interview
Generates technical questions and evaluates submitted answers using Gemini AI.

### Interview History
Stores previous interviews and supports searching, filtering and sorting.

### Report Generation
Exports interview history as CSV and individual performance reports as PDF.

##  Project Objective

To build an AI-assisted interview preparation system that helps candidates practise technical interviews, identify knowledge gaps and improve their answers through structured feedback.

##  Future Improvements

- User authentication
- Voice-based interview practice
- Speech-to-text integration
- Resume-based question generation
- Coding interview evaluation
- Persistent cloud database
- Personalized learning roadmap

##  Disclaimer

The evaluation scores are AI-generated practice feedback. They are not validated hiring predictions or guarantees of interview performance.

##  Author

Arnav Kumar
