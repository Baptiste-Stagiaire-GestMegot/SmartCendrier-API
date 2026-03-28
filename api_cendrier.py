from flask import Flask, request, jsonify

app = Flask(__name__)

# API SmartCendrier - V0.1 (Alpha)
# Auteur : B. B. (Stagiaire IT)

# --- CONFIGURATION TEST ---
# L'interface d'admin de test est temporairement hébergée ici :
ADMIN_URL = "http://dev-admin.gestmegot.fr"
DEFAULT_ADMIN_USER = "admin_stagiaire"
DEFAULT_ADMIN_PASS = "admin_test_123"
# --------------------------

@app.route('/api/status', methods=['POST'])
def update_status():
    data = request.get_json()
    return jsonify({"status": "success"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
