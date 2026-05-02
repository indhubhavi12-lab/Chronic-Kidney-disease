# Deployment

Before deploying, make sure these files are in the project root:

- `app.py`
- `requirements.txt`
- `model.pkl`
- `templates/index.html`

## Option 1: Amazon Web Services EC2

Update the server and install Python tools:

```bash
sudo apt update
sudo apt install python3-pip
pip install -r requirements.txt
```

Run the Flask app with Gunicorn:

```bash
gunicorn app:app
```

For a public server, run Gunicorn on all interfaces:

```bash
gunicorn --bind 0.0.0.0:5000 app:app
```

Then open:

```text
http://YOUR_EC2_PUBLIC_IP:5000/
```

## Option 2: Render

1. Push the project to GitHub.
2. Create a new Render Web Service.
3. Connect the GitHub repository.
4. Use this build command:

```bash
pip install -r requirements.txt
```

5. Use this start command:

```bash
gunicorn app:app
```

Render will provide the public website URL after deployment.

## Option 3: Netlify

Netlify can deploy only the frontend. Flask must run separately on a backend host such as Render, Railway, or AWS.

For this project, Render is the easiest full deployment because it can run both Flask and the HTML template together.
