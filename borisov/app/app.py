from flask import Flask, request, jsonify
import random

app = Flask(__name__)

# Временная база данных (в оперативной памяти)
jokes = [
    {"id": 1, "text": "Why do programmers prefer dark mode? Because light attracts bugs.", "category": "programming", "votes": 0},
    {"id": 2, "text": "Real programmers count from 0.", "category": "programming", "votes": 0}
]

@app.route('/jokes', methods=['GET'])
def get_jokes():
    category = request.args.get('category')
    if category:
        filtered = [j for j in jokes if j['category'] == category]
        return jsonify(filtered)
    return jsonify(jokes)

@app.route('/jokes/random', methods=['GET'])
def get_random():
    category = request.args.get('category')
    pool = [j for j in jokes if j['category'] == category] if category else jokes
    return jsonify(random.choice(pool) if pool else {})

@app.route('/jokes', methods=['POST'])
def add_joke():
    data = request.json
    new_joke = {
        "id": len(jokes) + 1,
        "text": data['text'],
        "category": data['category'],
        "votes": 0
    }
    jokes.append(new_joke)
    return jsonify(new_joke), 201

@app.route('/jokes/<int:joke_id>/vote', methods=['POST'])
def vote(joke_id):
    vote_type = request.json.get('vote')
    for joke in jokes:
        if joke['id'] == joke_id:
            if vote_type == 'up': joke['votes'] += 1
            elif vote_type == 'down': joke['votes'] -= 1
            return jsonify(joke)
    return jsonify({"error": "Not found"}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)