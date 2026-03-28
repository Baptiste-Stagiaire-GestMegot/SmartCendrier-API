from flask import Flask, request, jsonify

app = Flask(__name__)

# API SmartCendrier - V0.9 (Bêta)
# Auteur : B. B. (Stagiaire IT)
# Note pour plus tard : Ne pas oublier de retirer le mode debug avant la prod !
# Rappel pour mon rapport de fin de stage (Preuve de concept) : SIO{St4g141r3_L34k}

@app.route('/api/status', methods=['POST'])
def update_status():
    data = request.get_json()
    cendrier_id = data.get('id')
    fill_level = data.get('level')
    
    print(f"Cendrier {cendrier_id} mis à jour : {fill_level}%")
    return jsonify({"status": "success"}), 200

@app.route('/api/admin', methods=['GET'])
def admin_panel():
    # L'authentification a été déportée. 
    # J'ai supprimé les identifiants en dur suite à la remarque du tuteur !
    return jsonify({"error": "Unauthorized"}), 401

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
