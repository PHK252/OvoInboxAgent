# OVO Inbox: An AI teammate created for OVO hack 48

## A short summary
The goal of this project was to build an AI teammate capable of classifying an incoming brand email, extracting deal details and drafting a reply. The progress thus far is a chrome extension that allows an agent to analyze brand emails with a sidebar in gmail. The user can provide feedback on the suggested reply which is saved in a separate dashboard (not currently used for training). The best examples of the model output can be found in the data folder in the "evaluation_results.jsonl" file. ChatGPT was used for coding assistance throughout and I tuned areas like the frontend UI and prompt to obtain the best results I could. Specific implementation details can be seen below. 

## Screenshots

Gmail Screenshots:
<img width="1267" height="756" alt="ovoinboxgeneral" src="https://github.com/user-attachments/assets/d0d995c6-da84-421e-8a8b-f2c39338fc82" />
<img width="424" height="729" alt="details1" src="https://github.com/user-attachments/assets/9c5b2f0f-e219-4ba3-a66c-bf3de10e7272" />

Feedback Dashboard:
<img width="1477" height="759" alt="feedback" src="https://github.com/user-attachments/assets/7181429e-155f-4907-9242-339bfe2ca621" />

## Features

- **Email classification:** Categorizes incoming messages as brand inquiries, negotiations, follow-ups, existing deals, spam, or potential scams.
- **Deal extraction:** Identifies budgets, deliverables, deadlines, usage rights, exclusivity, and payment terms.
- **Creator fit analysis:** Evaluates how well an opportunity aligns with a creator's profile, platforms, audience, and preferences.
- **Risk detection:** Highlights suspicious requests, missing information, and potentially unfavorable deal terms.
- **Recommended actions:** Suggests whether to accept, negotiate, follow up, or reject an opportunity.
- **AI-generated replies:** Drafts contextual responses that managers can edit before inserting into Gmail.
- **Feedback tracking:** Records manager decisions to support future evaluation and improvement.

## Tech Stack

| Component | Technologies |
|---|---|
| Frontend | React, TypeScript, Vite |
| Backend | Python, FastAPI, SQLAlchemy |
| Database | SQLite |
| AI inference | Adaption API, Qwen 3.5 397B |
| Browser integration | Chrome Extension, Manifest V3 |

## Architecture

```text
Gmail
  |
  v
Chrome Extension
  |
  v
FastAPI Backend
  |
  +---- SQLite Database
  |
  +---- Adaption AI API
           |
           v
     Structured Analysis
           |
           v
  Creator Fit, Risk Assessment,
  Deal Extraction, Reply Draft
           |
           v
     Gmail Sidebar
```

## Getting Started

### Prerequisites

- Python 3.10+
- Node.js and npm
- Google Chrome
- An Adaption API key

### 1. Clone the repository

```bash
git clone <https://github.com/PHK252/OvoInboxAgent>
cd OvoInboxAgent
```

### 2. Configure the backend

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Open `backend/.env` and add your Adaption API key:

```env
ADAPTION_API_KEY=your_adaption_api_key
DEMO_MODE=false
```

### 3. Initialize the database

From the `backend` directory:

```bash
python -m app.seed
```

This creates the database tables and inserts sample creator and email data for demonstration.

### 4. Start the backend

Still inside `backend`:

```bash
uvicorn app.main:app --reload
```

The API runs at `http://localhost:8000`.

API documentation is available at `http://localhost:8000/docs`.

### 5. Start the frontend

Open a second terminal:

```bash
cd OvoInboxAgent/frontend
npm install
npm run dev
```

Open the local Vite URL printed in your terminal, usually `http://localhost:5173`.

### 6. Install the Chrome extension

1. Open `chrome://extensions` in Chrome.
2. Enable **Developer mode**.
3. Select **Load unpacked**.
4. Select the repository's `extension` folder.
5. Open Gmail and refresh the page.

The OVO Inbox sidebar should now be available in Gmail.

## Example Use Cases

The sample dataset was generated with the Adaption app (with 1000 row) and it is available in the data folder. It can be tested with evaluate_dataset.py. 

The data includes several types of brand correspondence:

- **New opportunity:** Evaluate a sponsorship offer and extract its proposed budget and deliverables.
- **Negotiation:** Identify terms that need clarification or negotiation before accepting.
- **Follow-up:** Review an existing conversation and draft an appropriate response.
- **Potential scam:** Flag suspicious requests for sensitive information.
- **Existing deal:** Review commercial terms and identify details that may need attention.

## Project Structure

```text
OvoInboxAgent/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── database.py
│   │   └── seed.py
│   ├── data/
│   ├── tests/
│   ├── .env.example
│   ├── requirements.txt
│   ├── evaluate_model.py
│   ├── split_dataset.py
│   ├── test_adaption.py
│   └── validate_dataset.py
│
├── extension/
│   ├── background.js
│   ├── content.js
│   ├── content.css
│   ├── manifest.json
│   ├── popup.html
│   ├── popup.js
│   └── popup.css
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── App.tsx
│   │   ├── App.css
│   │   └── index.css
│   ├── index.html
│   ├── package.json
│   ├── tsconfig.json
│   └── vite.config.ts
│
├── .gitattributes
├── .gitignore
└── README.md
```

## Future Improvements

- It could be a good idea to use user feedback along with corrected model responses to prepare a dataset that can be used to fine tune a model for this task. 
- Add support for multiple different creators so that the model can give more personalized recommendations. 
- The prompt needs to be tuned a lot more to get better results and reduce response times (it currently takes a few minutes to generate a response). Using a lightweight model might improve efficiency here as well. 
