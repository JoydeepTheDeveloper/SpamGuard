# ◈ SpamGuard – Email Security System

**An AI-powered Email Spam Detection System built with Python and Machine Learning.**

SpamGuard is a desktop-based email classification application that uses Natural Language Processing (NLP) and Machine Learning to identify whether an email message is **Spam** or **Ham (Legitimate)**.

The application provides an interactive dark-themed GUI where users can manually enter an email subject and message, analyze the content, view prediction confidence, and submit feedback.

---

## ✨ Features

- **Spam Detection:** Classifies email messages as Spam or Ham.
- **Machine Learning:** Uses Multinomial Naive Bayes for classification.
- **TF-IDF Vectorization:** Extracts meaningful textual features using Term Frequency–Inverse Document Frequency.
- **Interactive GUI:** Built with CustomTkinter and a modern dark-themed interface.
- **Confidence Score:** Displays the model's prediction confidence with a visual progress bar.
- **Quick Testing:** Includes sample Spam and Ham messages for demonstration.
- **Analysis History:** Maintains a session-based history of previously analyzed emails.
- **User Feedback:** Allows users to report incorrect predictions.
- **Model Persistence:** Saves the trained model using Joblib and loads it on subsequent executions.
- **Model Information:** Displays model configuration and classification performance metrics.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| CustomTkinter | Desktop GUI |
| Scikit-learn | Machine Learning |
| Pandas | Dataset processing |
| NumPy | Numerical operations |
| NLTK / Text Processing | Text preprocessing where applicable |
| Joblib | Model serialization |
| CSV | Dataset and feedback storage |

---

## 🧠 Machine Learning Architecture

SpamGuard uses a supervised machine learning approach.

**Algorithm:** Multinomial Naive Bayes (MNB)

**Feature Extraction:** TF-IDF Vectorizer

### Model Configuration

| Parameter | Configuration |
|---|---|
| Algorithm | Multinomial Naive Bayes |
| Vectorizer | TfidfVectorizer |
| Maximum Features | 10,000 |
| N-gram Range | (1, 2) |
| Stop Words | English |


### Classification Workflow

1. User enters an email subject and message.
2. The application combines the subject and message.
3. Text preprocessing is performed.
4. TF-IDF converts the text into numerical features.
5. The trained Naive Bayes model predicts the category.
6. The application displays the predicted class and confidence score.

---

## 📂 Project Structure

```text
Spam Message Detector/
│
├── main.py
├── SpamGuard.py
├── model.py
│
├── Merged_Email_Spam_Dataset.csv
│
├── model/
│   └── spam_detector.pkl
│
├── feedback.csv
│
├── requirements.txt
│
├──screenshots/
│   └── History.PNG, Model Configuration.PNG, Test1.PNG, Test2.PNG, Test3.PNG, Test4.PNG
│    
└── README.md
```

*Note: `feedback.csv` is generated when incorrect predictions are reported. The saved model file is generated when the model is first trained.*

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone <https://github.com/JoydeepTheDeveloper/SpamGuard.git>
```

### 2. Navigate to the Project Directory

```bash
cd "Spam Message Detector"
```

### 3. Create a Virtual Environment

```bash
python -m venv env
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\env\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

If you do not have a `requirements.txt` file yet, you can install the main dependencies using:

```bash
pip install customtkinter pandas numpy scikit-learn joblib
```

---

## ▶️ Running the Application

Execute the following command:

```bash
python main.py
```

On the first execution, if a saved model is unavailable, SpamGuard trains a new model using the provided dataset and saves it.

On subsequent executions, the application loads the existing trained model instead of training again.

---

## 📧 How to Use

1. Launch SpamGuard.
2. Navigate to **Email Analyzer**.
3. Enter the email subject.
4. Paste the email message into the text area.
5. Optionally use Sample Spam or Sample Ham for quick testing.
6. Click **Analyze Email**.
7. View the classification result and confidence score.
8. Use the feedback buttons if the prediction is incorrect.

---

## 📊 Application Modules

| Module | Description |
|---|---|
| Dashboard | Displays model statistics and recent analysis |
| Email Analyzer | Accepts and classifies email content |
| History | Displays previously analyzed messages during the current session |
| Model Info | Displays algorithm configuration and classification metrics |

---

## 🔮 Future Improvements

- Gmail integration for automated email analysis.
- Email scraping and extraction.
- Support for multiple email formats.
- Improved model performance using advanced NLP techniques.
- Continuous model improvement using verified user feedback.
- Persistent analysis history.
- Model comparison and evaluation dashboard.
- Detection of phishing URLs and suspicious attachments.

---

## ⚠️ Limitations

- Users currently need to manually paste email content.
- Classification performance depends on the quality and diversity of the training dataset.
- Confidence scores represent model estimates and should not be interpreted as guaranteed probabilities of correctness.
- Analysis history is currently maintained only during the active application session.
- User feedback is stored separately and does not automatically retrain the model.

---

## 👨‍💻 Developer

**Developed as a Python Machine Learning Project.**

Technologies: Python | Machine Learning | NLP | CustomTkinter

---

## 📜 License

This project is intended for educational and research purposes. Add an appropriate open-source license before distributing or publishing the repository.

---

**SpamGuard – Making Email Communication Safer, One Message at a Time.**