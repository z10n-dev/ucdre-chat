import os
import uuid
from datetime import datetime
from flask import Flask, jsonify, render_template, request, session

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret-change-in-production')

# ── In-memory store ───────────────────────────────────────────────
active_users = {}   # name.lower() -> display_name
chats = {}          # id -> {id, title, messages: [...]}


def _msg(sender, text):
    return {
        'id': str(uuid.uuid4()),
        'sender': sender,
        'text': text,
        'time': datetime.now().strftime('%H:%M'),
    }


def _seed():
    cid = str(uuid.uuid4())
    chats[cid] = {
        'id': cid,
        'title': 'Allgemein',
        'messages': [
            _msg('System', 'Willkommen im Klassenraum-Chat!'),
        ],
    }


_seed()

# ── Routes ────────────────────────────────────────────────────────

@app.route('/')
def index():
    user = session.get('user')
    # Re-register after server restart (session cookie survives, dict doesn't)
    if user and user.lower() not in active_users:
        active_users[user.lower()] = user
    chat_list = [{'id': c['id'], 'title': c['title']} for c in chats.values()]
    return render_template('index.html', user=user, chats=chat_list)


# F1 — Nutzerbeitritt
@app.route('/join', methods=['POST'])
def join():
    name = (request.form.get('name') or '').strip()
    if not name or len(name) > 30:
        return jsonify(error='Ungültiger Name.'), 400
    if name.lower() in active_users:
        return jsonify(error='Name bereits vergeben, bitte einen anderen wählen.'), 409
    active_users[name.lower()] = name
    session['user'] = name
    return jsonify(ok=True)


# F2 — Chaterstellung
@app.route('/chats', methods=['POST'])
def create_chat():
    if 'user' not in session:
        return jsonify(error='Nicht angemeldet.'), 401
    title = (request.form.get('title') or '').strip()
    if not title or len(title) > 50:
        return jsonify(error='Ungültiger Chatname.'), 400
    if any(c['title'].lower() == title.lower() for c in chats.values()):
        return jsonify(error='Chatname bereits vergeben.'), 409
    cid = str(uuid.uuid4())
    chats[cid] = {'id': cid, 'title': title, 'messages': []}
    return jsonify(id=cid, title=title), 201


# F3 — Nachrichtenanzeige
@app.route('/chats/<chat_id>/messages')
def get_messages(chat_id):
    if 'user' not in session:
        return jsonify(error='Nicht angemeldet.'), 401
    chat = chats.get(chat_id)
    if not chat:
        return jsonify(error='Chat nicht gefunden.'), 404
    return jsonify(messages=chat['messages'][-100:])


# F4 — Nachrichtenversand
@app.route('/chats/<chat_id>/messages', methods=['POST'])
def send_message(chat_id):
    if 'user' not in session:
        return jsonify(error='Nicht angemeldet.'), 401
    chat = chats.get(chat_id)
    if not chat:
        return jsonify(error='Chat nicht gefunden.'), 404
    text = (request.form.get('text') or '').strip()
    if not text or len(text) > 500:
        return jsonify(error='Ungültige Nachricht.'), 400
    msg = _msg(session['user'], text)
    chat['messages'].append(msg)
    return jsonify(msg), 201


# F5 — Chat-Beitritt via Name
@app.route('/find-chat')
def find_chat():
    if 'user' not in session:
        return jsonify(error='Nicht angemeldet.'), 401
    name = (request.args.get('name') or '').strip()
    chat = next((c for c in chats.values() if c['title'].lower() == name.lower()), None)
    if not chat:
        return jsonify(error='Kein Chat mit diesem Namen gefunden.'), 404
    return jsonify(id=chat['id'], title=chat['title'])


if __name__ == '__main__':
    app.run(debug=True)
