# Green Pulse

Run the notebook first to train the model and generate these files.
Install with pip install -r requirements.txt and run uvicorn app:app.
Tests: python -m pytest -q. Interactive demo: /docs.
Before updating, retain the previous tagged Docker image and model.
If input drift or alert error rises, check station logs and confirm using
trusted measurements. Redeploy the previous tagged image when appropriate,
then check /health and a known /predict example before restoring traffic.
