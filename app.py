from flask import Flask, jsonify, request, abort, render_template
import json
import os

app = Flask(__name__)

# Fichier JSON pour sauvegarder les tickets
FILE = "tickets.json"

# Charger les tickets existants ou initialiser
if os.path.exists(FILE):
    with open(FILE, "r", encoding="utf-8") as f:
        tickets = json.load(f)
        # Convertir les clés en int (JSON transforme les clés en str)
        tickets = {int(k): v for k, v in tickets.items()}
        next_id = max(tickets.keys()) + 1 if tickets else 1
else:
    tickets = {}
    next_id = 1

# Fonction pour sauvegarder les tickets dans le fichier
def save_tickets():
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(tickets, f, indent=2, ensure_ascii=False)

# Route pour servir le frontend
@app.route('/')
def home():
    return render_template("index.html")

# GET tous les tickets
@app.route('/tickets', methods=['GET'])
def get_tickets():
    return jsonify(list(tickets.values()))

# POST créer un ticket
@app.route('/tickets', methods=['POST'])
def create_ticket():
    global next_id
    data = request.get_json()
    if not data or 'title' not in data or 'description' not in data:
        abort(400)  # Bad Request
    ticket = {
        'id': next_id,
        'title': data['title'],
        'description': data['description'],
        'status': data.get('status', 'open')
    }
    tickets[next_id] = ticket
    next_id += 1
    save_tickets()  # sauvegarde après création
    return jsonify(ticket), 201

# PUT mettre à jour un ticket
@app.route('/tickets/<int:ticket_id>', methods=['PUT'])
def update_ticket(ticket_id):
    ticket = tickets.get(ticket_id)
    if not ticket:
        abort(404)
    data = request.get_json()
    ticket['title'] = data.get('title', ticket['title'])
    ticket['description'] = data.get('description', ticket['description'])
    ticket['status'] = data.get('status', ticket['status'])
    save_tickets()  # sauvegarde après modification
    return jsonify(ticket)

# DELETE supprimer un ticket
@app.route('/tickets/<int:ticket_id>', methods=['DELETE'])
def delete_ticket(ticket_id):
    if ticket_id not in tickets:
        abort(404)
    del tickets[ticket_id]
    save_tickets()  # sauvegarde après suppression
    return '', 204

if __name__ == '__main__':
    app.run(debug=True)
