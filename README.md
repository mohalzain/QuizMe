# QuizMe

> This won't take long.

**Status: work in progress.** The core loop works. Validation and error handling are still being finished. See [Roadmap](#roadmap).

Type any topic and get 5 multiple-choice questions generated on the spot. Pick an answer, see whether it's right, and keep trying until you get it.

The backend is FastAPI and uses an OpenAI model to write the questions. The LLM output is parsed into Pydantic models, so the backend always gets questions in a known shape. The frontend is plain HTML, CSS and JavaScript, with no framework and no build step.

## How it works

1. You enter a topic on the quiz page.
2. The frontend sends it to `POST /api`.
3. The backend asks the LLM for 5 MCQs using structured output. The response is parsed straight into a Pydantic model (`Questions` → list of `question`, `answers`, `correct`).
4. The questions go back to the browser. The backend stores the quiz in a session tied to a `track-id` cookie.
5. Each time you click an answer, the frontend calls `POST /check-answer-api`, and the server checks it against the stored quiz.

## Project structure

```
.
├── .env                         # OPENAI_API_KEY (not committed)
├── backend/
│   └── src/
│       ├── main.py               # FastAPI app: routes, serves the frontend
│       ├── handler.py            # handles /api requests, creates sessions
│       ├── question_generator.py # calls the LLM, parses the output
│       ├── llm_validation.py     # Pydantic models for the LLM output
│       ├── sessions_states.py    # in-memory session store
│       └── verify_answers.py     # checks a submitted answer
└── frontend/
    ├── home.html                 # landing page
    ├── index.html                # quiz page
    └── static/
        ├── css/
        │   ├── home.css
        │   └── style.css
        └── js/
            └── script.js
```

Each backend file has one job. The routes in `main.py` only pass requests on to the module that handles them.

## Setup

### Requirements

- Python 3.10+
- An OpenAI API key

### Install

```bash
git clone https://github.com/mohalzain/QuizMe.git
cd QuizMe

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install fastapi uvicorn openai python-dotenv python-multipart
```

### Environment

Create a `.env` file in the project root:

```
OPENAI_API_KEY=your-key-here
```

Don't commit this file. Keep `.env` in `.gitignore`.

### Run

Start the server from `backend/src` so the `.env` path (`../../.env`) resolves:

```bash
cd backend/src
uvicorn main:app --reload
```

Then open http://127.0.0.1:8000.

## API

Both endpoints take JSON.

### `POST /api`

Generates questions for a topic and starts a session.

Request:

```json
{ "topic": "Linear algebra" }
```

Response:

```json
{
  "status": "success",
  "data": {
    "questions": [
      {
        "question": "What is the rank of the n×n identity matrix?",
        "answers": ["0", "1", "n", "n^2"],
        "correct": "n"
      }
    ]
  }
}
```

It also sets a `track-id` cookie that identifies the session. If the topic isn't something the model can quiz on, `questions` is an empty list.

### `POST /check-answer-api`

Checks one answer against the stored quiz. The `track-id` cookie must be present.

Request:

```json
{ "question_index": 0, "answer": "n" }
```

Response:

```json
{ "message": "success", "data": 1 }
```

`data` is `1` for correct, `0` for wrong.

## Roadmap

### Done

- [x] Landing page and quiz page
- [x] Topic input that generates 5 MCQs through the LLM
- [x] Retry until you get it right, with a try counter
- [x] LLM output parsed into Pydantic models (structured output)
- [x] Backend split into modules by responsibility

### To do

- [ ] Enforce the quiz rules in the schema (4 distinct answers, `correct` must be one of them)
- [ ] Retry the LLM call when its output fails validation
- [ ] Remove `correct` from the `/api` response so answers stay on the server
- [ ] Pydantic request models instead of manual content-type handling
- [ ] Random session IDs instead of an incrementing counter
- [ ] Proper HTTP error responses instead of catch-all `except`
- [ ] Move sessions out of memory (Redis or a database)
- [ ] Score screen at the end of a quiz
- [ ] Let the user pick how many questions to get

## Known limitations (for now)

- The `/api` response includes the correct answers, so they're visible in the browser's network tab.
- Sessions live in a Python dict in memory. They're lost on restart and aren't shared between workers.
- `track-id` is an incrementing number, so anyone can change it to reach another user's session.
- Errors return a generic failure message with status 200 instead of a proper HTTP error code.

## Tech stack

- **Backend:** FastAPI, Pydantic, OpenAI Python SDK
- **Frontend:** HTML, CSS, vanilla JavaScript
- **Hosting:** AWS EC2