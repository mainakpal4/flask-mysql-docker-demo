from flask import Flask, jsonify
import os
import pymysql

app = Flask(__name__)

# Match these with your docker-compose.yml environment variables
DB_HOST = os.environ.get("MYSQL_HOST", "db")
DB_USER = os.environ.get("MYSQL_USER", "root")  # Changed default to "root"
DB_PASS = os.environ.get("MYSQL_PASSWORD", "rootpassword")  # Changed default to "rootpassword"
DB_NAME = os.environ.get("MYSQL_DB", "testdb")  # Changed to MYSQL_DB to match docker-compose

def get_db_connection():
    return pymysql.connect(
        host=DB_HOST, 
        user=DB_USER, 
        password=DB_PASS, 
        database=DB_NAME,  # Changed from 'db' to 'database'
        cursorclass=pymysql.cursors.DictCursor
    )

@app.route("/")
def index():
    try:
        conn = get_db_connection()
        with conn.cursor() as cur:
            cur.execute("SELECT NOW() AS now;")
            row = cur.fetchone()
        conn.close()
        return jsonify({"message":"Hello from Flask in Docker!", "db_time": row["now"]})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)  # Added debug=True for better error messages