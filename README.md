# MeetWise AI
### AI-Powered Meeting Minutes and Action Tracking System

MeetWise AI is a Python-based meeting assistant that processes meeting transcripts and automatically generates structured meeting minutes.

It combines Natural Language Processing (NLP), Machine Learning (ML), and rule-based text extraction to identify important meeting information and simplify meeting documentation.

## Features

- **Meeting Summarization:** Generates concise summaries using TF-IDF-based extractive summarization.
- **Action Item Extraction:** Identifies assigned tasks and responsible team members.
- **Decision Detection:** Extracts important decisions made during meetings.
- **Deadline Detection:** Identifies dates, weekdays, and relative deadlines.
- **Issue Detection:** Identifies unresolved issues and pending tasks.
- **Risk Analysis:** Detects potential project risks.
- **AI Sentence Classification:** Classifies meeting sentences into five categories.
- **Follow-up Email Generation:** Creates structured follow-up email drafts.
- **PDF Generation:** Exports meeting minutes as PDF reports.
- **Meeting History:** Stores and retrieves previous meeting records using SQLite.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web application interface |
| Scikit-learn | Machine Learning |
| NLTK | Natural Language Processing |
| TF-IDF | Text feature extraction and summarization |
| Logistic Regression | Sentence classification |
| Pandas | Dataset handling |
| NumPy | Numerical operations |
| SQLite | Meeting data storage |
| ReportLab | PDF generation |

## Machine Learning Implementation

MeetWise AI uses a supervised Machine Learning pipeline for meeting sentence classification.

### Model Architecture

1. Meeting sentences are collected and labelled.
2. TF-IDF Vectorizer converts text into numerical features.
3. Logistic Regression classifies each sentence.
4. The model predicts one of five categories:
   - Action
   - Decision
   - Risk
   - Issue
   - Discussion
5. A confidence score is displayed for each prediction.

### Dataset

The custom dataset contains 250 labelled meeting sentences.

| Category | Examples |
|---|---:|
| Action | 50 |
| Decision | 50 |
| Risk | 50 |
| Issue | 50 |
| Discussion | 50 |
| **Total** | **250** |

### Model Evaluation

The classifier was evaluated using a stratified train-test split.

- Training data: 60%
- Testing data: 40%
- Accuracy: 89%
- Weighted F1-score: 0.89

**Note:** These results are based on a relatively small custom dataset. Performance may vary on real-world meeting transcripts. The confidence scores are model scores and are not calibrated probabilities.

## Project Structure

```text
MeetWise-AI/
│
├── ai_engine/
│   ├── dataset_builder.py
│   ├── train_classifier.py
│   ├── predictor.py
│   ├── evaluate_model.py
│   ├── meeting_dataset.csv
│   └── meeting_classifier.pkl
│
├── database/
│   ├── __init__.py
│   └── db_manager.py
│
├── modules/
│   ├── __init__.py
│   ├── text_processor.py
│   ├── summarizer.py
│   ├── action_extractor.py
│   ├── decision_extractor.py
│   ├── deadline_detector.py
│   ├── issue_detector.py
│   └── email_generator.py
│
├── sample_transcripts/
│
├── utils/
│   └── pdf_generator.py
│
├── app.py
├── app_backup.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd MeetWise-AI
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Train the Machine Learning Model

```bash
python ai_engine/dataset_builder.py
python ai_engine/train_classifier.py
```

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## How to Use

1. Launch MeetWise AI.
2. Navigate to the New Meeting section.
3. Enter a meeting title.
4. Upload a meeting transcript in TXT format.
5. Generate meeting minutes.
6. Review the summary, action items, decisions, deadlines, issues, and risks.
7. View AI sentence classifications.
8. Generate a follow-up email.
9. Download the meeting minutes as a PDF.
10. Access previously processed meetings through Meeting History.

## Limitations

- The classification model uses a relatively small custom dataset.
- The summarizer uses extractive TF-IDF techniques rather than a generative language model.
- Action items, decisions, deadlines, issues, and risks use rule-based extraction and may not identify every possible variation in natural language.
- Date interpretation can depend on the meeting date and wording used in the transcript.

## Future Scope

- Expand the training dataset with diverse real-world meeting transcripts.
- Improve classification performance through further model evaluation.
- Support additional transcript formats.
- Introduce speaker identification.
- Explore advanced NLP-based summarization.
- Add calendar and task-management integration.

## Project Objective

The objective of MeetWise AI is to reduce manual meeting documentation, improve task accountability, and make important meeting information easier to organize and access.

---

**MeetWise AI | Turning Meeting Conversations into Actionable Insights.**