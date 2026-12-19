# Flask User Routes API

A minimal, modular **Flask** REST API demonstrating separation of concerns across `app.py`, `user_routes.py`, and `user_model.py`, exposing a `GET /api/users` endpoint.

## Features

- Separates route registration (`user_routes.py`), data retrieval (`user_model.py`), and app initialization (`app.py`).
- Registers `/api/users` via `register_routes(app)` and returns a JSON array of users.
- Includes a sample `user_model.get_users()` implementation so the project runs out of the box.

## Project Structure

```text
flask_user_routes/
├── app.py              # Flask app creation and route registration entrypoint
├── user_routes.py      # register_routes(app) with GET /api/users
├── user_model.py       # Sample get_users() data provider
├── requirements.txt    # Python dependencies (Flask)
├── .gitignore          # Git ignore rules
└── README.md           # Project documentation
```

## API Endpoint

| Method | Endpoint     | Description                   |
| ------ | ------------ | ----------------------------- |
| `GET`  | `/api/users` | Returns a JSON list of users  |

## Getting Started

### Prerequisites

- Python 3.8 or higher

### Installation & Usage

1. Clone the repository:
   ```bash
   git clone https://github.com/manthandchauhan109-arch/flask_user_routes.git
   cd flask_user_routes
   ```

2. (Optional) Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows (PowerShell)
   .venv\Scripts\Activate.ps1
   # macOS / Linux
   source .venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the server:
   ```bash
   python app.py
   ```
   *(Or use `flask --app app run --debug`.)*

5. Test the endpoint:
   ```bash
   curl http://127.0.0.1:5000/api/users
   ```

   Expected response:
   ```json
   [
     { "id": 1, "name": "Alice", "role": "Admin" },
     { "id": 2, "name": "Bob", "role": "User" }
   ]
   ```

## Notes

- Added placeholder `user_model.py` and `app.py` so `user_routes.py` can be imported and run directly. Replace `get_users()` with your own database query when needed.
