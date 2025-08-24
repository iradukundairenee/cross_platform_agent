import os
import json
from dotenv import load_dotenv

load_dotenv()

config = {
    "installed": {
        "client_id": os.getenv("GOOGLE_CLIENT_ID"),
        "project_id": os.getenv("GOOGLE_PROJECT_ID"),
        "auth_uri": os.getenv("GOOGLE_AUTH_URI"),
        "token_uri": os.getenv("GOOGLE_TOKEN_URI"),
        "auth_provider_x509_cert_url": os.getenv("GOOGLE_AUTH_PROVIDER_CERT_URL"),
        "client_secret": os.getenv("GOOGLE_CLIENT_SECRET"),
        "redirect_uris": [os.getenv("GOOGLE_REDIRECT_URI")]
    }
}

# Check for missing values
missing = [k for k, v in config["installed"].items() if not v]
if missing:
    raise ValueError(f"Missing environment variables: {missing}")

with open("credentials.json", "w") as f:
    json.dump(config, f, indent=2)

print("✅ credentials.json generated successfully.")
