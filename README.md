# OVO Inbox

**An AI teammate that helps creator managers evaluate brand deals and respond to opportunities directly from their inbox.**

OVO Inbox analyzes incoming brand emails, extracts deal terms, evaluates creator fit and potential risks, and drafts contextual replies. It helps creator managers move from reading an email to making an informed deal decision in minutes.

## The Problem

Creator managers receive a constant stream of brand partnership emails. Each opportunity requires manually reviewing the conversation, extracting commercial terms, checking whether the deal fits the creator, identifying unfavorable conditions, and writing a response.

OVO Inbox automates this workflow while keeping the manager in control of the final decision.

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

The sample dataset includes several types of brand correspondence:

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
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── App.tsx
│   │   ├── App.css
│   │   └── index.css
│   └── package.json
└── extension/
    ├── manifest.json
    ├── background.js
    ├── content.js
    ├── content.css
    ├── popup.html
    ├── popup.js
    └── popup.css
```

## Future Improvements

- Learn from manager feedback to improve recommendations.
- Support multiple creator profiles and personalized deal preferences.
- Integrate directly with creator management platforms.
- Improve deal benchmarking using historical partnership data.

---

Built for OVO Hack 48.