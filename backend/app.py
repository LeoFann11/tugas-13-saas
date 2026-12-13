from datetime import datetime, timezone
from flask import Flask, jsonify
from flask_cors import CORS
from config import Config

app = Flask(__name__)
CORS(app)

TENANTS = [
    {"id": "tenant-01", "name": "PT Nusantara Digital", "plan": "Enterprise"},
    {"id": "tenant-02", "name": "CV Maju Bersama", "plan": "Pro"},
]

@app.get("/api/health")
def health():
    return jsonify({
        "status": "OK",
        "service": Config.APP_NAME,
        "environment": Config.APP_ENV,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    })

@app.get("/api/tenants")
def get_tenants():
    return jsonify({
        "environment": Config.APP_ENV,
        "total": len(TENANTS),
        "data": TENANTS,
    })

if __name__ == "__main__":
    print(f"[{Config.APP_ENV}] {Config.APP_NAME} berjalan di http://localhost:{Config.BACKEND_PORT}")
    app.run(host="0.0.0.0", port=Config.BACKEND_PORT, debug=True)