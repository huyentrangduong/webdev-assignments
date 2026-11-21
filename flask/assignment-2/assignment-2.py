
from flask import Flask, jsonify
import json

app = Flask(__name__)
from pathlib import Path

file_path = Path(__file__).parent / "dictionary.json"

with open(file_path, encoding="utf-8") as file:
    dictionary = json.load(file)


@app.route('/translate/<word>')
def translate(word):
    if word in dictionary:
        result = {
            "English": word,
            "Finnish": dictionary[word]
        }
        return jsonify(result)

    else:
        return jsonify({"error": "Word not found"}), 404

@app.route('/words')
def words():
    return jsonify(list(dictionary.keys()))

if __name__ == '__main__':
    app.run(debug=True, port=3000)
