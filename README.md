# 🧠 Smart Typing Assistant

\<p align="center">
&#x20; \<img src="[https://capsule-render.vercel.app/api?type=waving&color=0:00C9FF,50:3498DB,100:6A5AE0&height=220&section=header&text=Smart%20Typing%20Assistant&fontSize=42&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=Type%20Smarter%20%7C%20Work%20Better&descAlignY=60&descSize=20](https://capsule-render.vercel.app/api?type=waving\&color=0:00C9FF,50:3498DB,100:6A5AE0\&height=220\&section=header\&text=Smart%20Typing%20Assistant\&fontSize=42\&fontColor=ffffff\&animation=fadeIn\&fontAlignY=38\&desc=Type%20Smarter%20%7C%20Work%20Better\&descAlignY=60\&descSize=20)" width="100%" alt="Smart Typing Assistant banner"/>
\</p>

\<p align="center">   \<img src="[https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=21&pause=1000&color=3498DB&center=true&vCenter=true&width=700&lines=Intelligent+Autocomplete;Smart+Spelling+Correction;Natural+Language+Processing;Interactive+Text+Analytics](https://readme-typing-svg.demolab.com?font=Fira+Code\&weight=600\&size=21\&pause=1000\&color=3498DB\&center=true\&vCenter=true\&width=700\&lines=Intelligent+Autocomplete;Smart+Spelling+Correction;Natural+Language+Processing;Interactive+Text+Analytics)" alt="Animated typing introduction"/> \</p>

\<p align="center">   \<b>An NLP-powered platform for smarter, faster and more intelligent typing.\</b> \</p>

\<p align="center">   ![Python]\([https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge\&logo=python\&logoColor=white))   ![Streamlit]\([https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge\&logo=streamlit\&logoColor=white))   ![NLP]\([https://img.shields.io/badge/NLP-Intelligence-8A2BE2?style=for-the-badge](https://img.shields.io/badge/NLP-Intelligence-8A2BE2?style=for-the-badge))   ![Internship]\([https://img.shields.io/badge/Internship-Oasis%20Infobyte-00A86B?style=for-the-badge](https://img.shields.io/badge/Internship-Oasis%20Infobyte-00A86B?style=for-the-badge)) \</p>

---

## 🌌 Project Showcase



*Explore the Smart Typing Assistant through its visual project showcase.*

## 💡 About the Project

Smart Typing Assistant is an interactive Natural Language Processing application developed using Python and Streamlit.

It combines three major text intelligence capabilities:

- 🔮 **Autocomplete:** Predicts possible next words using contextual language models.
- ✍️ **Autocorrect:** Identifies spelling mistakes and suggests corrections.
- 📊 **Text Analytics:** Extracts meaningful statistics and word-frequency insights.
- 📁 **Correction History:** Tracks spelling correction activity during the current session.

The goal is to build an all-in-one typing assistant with an interactive and user-friendly dashboard.

## ⚡ Explore the Intelligence Modules

### 🔮 01. Smart Autocomplete

Predicts possible next words based on the entered phrase.

**Powered by:**

- Bigram language model
- Trigram language model
- Context-based frequency analysis
- Ranked word suggestions
- Prediction confidence percentages

**Example:**

Input: `i love machine`

Possible suggestions:

1. learning
2. intelligence
3. technology

### ✍️ 02. Intelligent Autocorrect

Identifies spelling mistakes and generates corrected text.

**Features:**

- Spelling mistake detection
- Word-level correction
- Capitalization preservation where possible
- Punctuation preservation
- Correction tracking

**Before:**

```text
I am lerning pythn and machne lerning.
```

**After:**

```text
I am learning python and machine learning.
```

### 📊 03. Text Intelligence

Transforms written text into meaningful analytical insights.

| Analysis       | Description                    |
| -------------- | ------------------------------ |
| Total Words    | Counts all words               |
| Unique Words   | Identifies distinct words      |
| Sentences      | Counts sentences               |
| Average Length | Calculates average word length |
| Word Frequency | Finds frequently used words    |

Includes interactive charts and word-frequency visualizations.

### 📁 04. Correction History

Tracks spelling corrections made during the current session.

- Total texts corrected
- Total spelling corrections
- Original and corrected text records
- Correction history table
- CSV export functionality

### 🏠 05. Executive Overview

A centralized dashboard providing easy navigation to all project modules through a modern Streamlit interface.

## 📈 Project Test Results

**Sample Text Analysis**

| Metric              | Result |
| ------------------- | -----: |
| Total Words         |     10 |
| Unique Words        |      7 |
| Sentences           |      3 |
| Average Word Length |    4.8 |

**Sample Correction Test**

| Metric               | Result |
| -------------------- | -----: |
| Texts Corrected      |      1 |
| Spelling Corrections |      4 |

*These are results from sample tests, not overall accuracy measurements.*

## 🔄 How the System Works

```mermaid
flowchart TD
    A[User Input] --> B[Streamlit Dashboard]
    B --> C{Select Module}
    C --> D[Autocomplete]
    C --> E[Autocorrect]
    C --> F[Text Analytics]
    D --> G[Context-based Predictions]
    E --> H[Spelling Corrections]
    F --> I[Text Insights and Charts]
    G --> J[Display Results]
    H --> J
    I --> J
    J --> K[Correction History]
```

## 🛠️ Technology Ecosystem

| Technology                | Purpose                     |
| ------------------------- | --------------------------- |
| Python                    | Core programming language   |
| Streamlit                 | Interactive web application |
| PySpellChecker            | Spelling correction         |
| Pandas                    | Data processing             |
| Plotly                    | Interactive visualizations  |
| Regular Expressions       | Text preprocessing          |
| Bigram and Trigram Models | Contextual word prediction  |
| Git and GitHub            | Version control             |

## 📂 Project Architecture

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

## 🚀 Run the Project Locally

**Step 1 — Clone the repository**

```bash
git clone https://github.com/Vidya0210/Task_2_Autocomplete_Autocorrect.git
```

**Step 2 — Open the project folder**

```bash
cd Task_2_Autocomplete_Autocorrect
```

**Step 3 — Install dependencies**

```bash
python -m pip install -r requirements.txt
```

**Step 4 — Launch the application**

```bash
python -m streamlit run dashboard.py
```

**Step 5 — Open in your browser**

```text
http://localhost:8501
```

## 🎬 Animated Project Walkthrough



*From spelling correction to intelligent word prediction — explore smarter typing.*

## 🔮 Future Enhancements

- Advanced contextual language models
- Larger autocomplete training corpus
- Multilingual spelling correction
- Persistent correction history
- Voice-based typing
- Real-time typing suggestions
- Enhanced animated dashboard interface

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

\<p align="center">
&#x20; \<img src="[https://capsule-render.vercel.app/api?type=waving&color=0:00C9FF,50:3498DB,100:6A5AE0&height=130&section=footer](https://capsule-render.vercel.app/api?type=waving\&color=0:00C9FF,50:3498DB,100:6A5AE0\&height=130\&section=footer)" width="100%" alt="Footer banner"/>
\</p>

\<p align="center">
&#x20; \<b>💙 SMART TYPING ASSISTANT\</b>\<br/>
&#x20; \<i>Type Smarter. Work Better. Build Smarter.\</i>\<br/>\<br/>
&#x20; ⭐ If you like this project, give it a star!
\</p>
