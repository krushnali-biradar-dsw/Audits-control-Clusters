from flask import Flask, jsonify
from datetime import datetime
import psycopg2

app = Flask(__name__)

def get_db_connection():
    return psycopg2.connect(
        host="postgres-service.wire-demo.svc.cluster.local",
        database="wiredb",
        user="wireuser",
        password="wirepass",
        port=5432
    )

@app.route("/")
def index():
    try:
        conn = get_db_connection()
        conn.close()
        return jsonify({
            "message": "Connected to Postgres!",
            "time": str(datetime.utcnow()),
            "source": "CLUSTER via Telepresence (fallback)"
        })
    except Exception as e:
        return jsonify({"error": str(e)})

@app.route("/test")
def test_route():
    return jsonify({
        "source": "LOCAL via Telepresence",
        "path": "/test",
        "time": str(datetime.utcnow())
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
