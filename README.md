
# Smart Typing Assistant

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:00C9FF,50:3498DB,100:6A5AE0&height=200&section=header&text=Smart%20Typing%20Assistant&fontSize=40&fontColor=ffffff" width="100%" alt="Smart Typing Assistant Banner">
</p>

<p align="center">
  <b>Type Smarter. Work Better.</b><br>
  An NLP-powered platform for intelligent typing and text analysis.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white">
  <img src="https://img.shields.io/badge/NLP-8A2BE2?style=for-the-badge">
  <img src="https://img.shields.io/badge/Oasis%20Infobyte-Internship-00A86B?style=for-the-badge">
</p>

---

## 🌌 Project Showcase

<p align="center">
  <img src="assets/smart-typing-assistant-demo.png" width="100%" alt="Smart Typing Assistant Demo">
</p>

## 💡 About the Project

Smart Typing Assistant is an interactive Natural Language Processing application developed using Python and Streamlit.

It combines four useful capabilities:

- 🔮 **Autocomplete:** Predicts possible next words using contextual language models.
- ✍️ **Autocorrect:** Identifies spelling mistakes and suggests corrections.
- 📊 **Text Analytics:** Extracts meaningful statistics and word-frequency insights.
- 📁 **Correction History:** Tracks spelling correction activity during the current session.

## ⚡ Main Features

### 🔮 1. Smart Autocomplete

- Bigram and Trigram language models
- Context-based frequency analysis
- Ranked word suggestions
- Prediction confidence percentages

### ✍️ 2. Intelligent Autocorrect

- Spelling mistake detection
- Word-level correction
- Capitalization preservation where possible
- Punctuation preservation
- Correction tracking

**Example**

Before:
`I am lerning pythn and machne lerning.`

After:
`I am learning python and machine learning.`

### 📊 3. Text Intelligence

| Analysis | Description |
|---|---|
| Total Words | Counts all words |
| Unique Words | Identifies distinct words |
| Sentences | Counts sentences |
| Average Length | Calculates average word length |
| Word Frequency | Finds frequently used words |

### 📁 4. Correction History

- Total texts corrected
- Total spelling corrections
- Original and corrected text records
- Correction history table
- CSV export functionality

### 🏠 5. Executive Overview

A centralized dashboard for navigating all project modules.

## 📈 Sample Test Results

**Text Analysis**

| Metric | Result |
|---|---:|
| Total Words | 10 |
| Unique Words | 7 |
| Sentences | 3 |
| Average Word Length | 4.8 |

**Autocorrect**

| Metric | Result |
|---|---:|
| Texts Corrected | 1 |
| Spelling Corrections | 4 |

*These are sample test results, not overall accuracy measurements.*

## 🔄 System Workflow

```mermaid
flowchart TD
    A[User Input] --> B[Streamlit Dashboard]
    B --> C{Select Module}
    C --> D[Autocomplete]
    C --> E[Autocorrect]
    C --> F[Text Analytics]
    D --> G[Word Predictions]
    E --> H[Spelling Corrections]
    F --> I[Text Insights]
    G --> J[Display Results]
    H --> J
    I --> J
    J --> K[Correction History]
```

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Interactive dashboard |
| PySpellChecker | Spelling correction |
| Pandas | Data processing |
| Plotly | Interactive visualizations |
| Regular Expressions | Text preprocessing |
| Bigram and Trigram Models | Contextual prediction |
| Git and GitHub | Version control |

## 📂 Project Structure

```text
Task_2_Autocomplete_Autocorrect/
│
├── assets/
│   ├── smart-typing-assistant-demo.png
│   └── smart-typing-assistant-animation.gif
│
├── src/
│   ├── autocorrect.py
│   ├── autocomplete.py
│   └── text_analysis.py
│
├── dashboard.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 🚀 Run Locally

**1. Clone the repository**

```bash
git clone https://github.com/Vidya0210/Task_2_Autocomplete_Autocorrect.git
```

**2. Enter the project folder**

```bash
cd Task_2_Autocomplete_Autocorrect
```

**3. Install dependencies**

```bash
python -m pip install -r requirements.txt
```

**4. Run the application**

```bash
python -m streamlit run dashboard.py
```

**5. Open in your browser**

`http://localhost:8501`

## 🎬 Animated Project Walkthrough

<p align="center">
  <img src="assets/smart-typing-assistant-animation.gif" width="90%" alt="Smart Typing Assistant Animated Walkthrough">
</p>

## 🔮 Future Enhancements

- Advanced contextual language models
- Larger autocomplete training corpus
- Multilingual spelling correction
- Persistent correction history
- Voice-based typing
- Real-time typing suggestions

## 📚 What I Learned

- Natural Language Processing fundamentals
- Bigram and Trigram language models
- Text preprocessing and regular expressions
- Spelling correction techniques
- Python application development
- Interactive data visualization
- Streamlit dashboard development

## 👩‍💻 Developer

**Vidyalakshmee Beerappa Habagonde**

Final-Year Computer Science and Engineering Student

**Oasis Infobyte Internship | Task 2**

- [GitHub Profile](https://github.com/Vidya0210)
- [LinkedIn Profile](https://www.linkedin.com/in/vidyalakshmee-habagonde/)

---

<p align="center">
  <b>💙 SMART TYPING ASSISTANT</b><br>
  <i>Type Smarter. Work Better. Build Smarter.</i><br><br>
  ⭐ If you like this project, give it a star!
</p>
