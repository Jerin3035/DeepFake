# DeepFake Image Detection

A Flask app that classifies an uploaded image using a pretrained image classifier. The result page displays the predicted label and model confidence.

## Local setup

Create a virtual environment and install the dependencies.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows, activate the environment with `.venv\Scripts\Activate.ps1`.

```bash
python app.py
```

Open the local address printed by Flask and choose an image to classify. The model is downloaded from Hugging Face on first use. CUDA is used when available, with CPU as the fallback.

## Project files

- `app.py` handles the upload and result page.
- `model.py` loads the classifier and runs inference.
- `templates/` and `static/` contain the web interface.

The classifier's confidence is an estimate. Results should be reviewed alongside other evidence.
