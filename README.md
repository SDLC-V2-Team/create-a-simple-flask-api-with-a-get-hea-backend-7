# Flask Hello API

A minimal Flask API with two endpoints.

## Endpoints

- `GET /` – Returns "Hello World" (200)
- `GET /health` – Returns empty body with status 200

## Local Development

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux/macOS
   venv\Scripts\activate      # Windows
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   python app.py
   ```

The server will start on `http://localhost:5000`.

## Running Tests

```bash
python -m unittest tests/test_app.py
```

## Docker

Build and run with Docker:

```bash
docker build -t flask-hello-api .
docker run -p 5000:5000 flask-hello-api
```
