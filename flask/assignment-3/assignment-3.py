
from flask import Flask, jsonify, request
import json
from pathlib import Path

app = Flask(__name__)
from pathlib import Path

file_path = Path(__file__).parent / "dictionary.json"

with open(file_path, encoding="utf-8") as file:
    dictionary = json.load(file)


@app.route('/translate/<word>')
def translate(word):
    word = word.lower()

    if word in dictionary:
        result = {
            "English": word,
            "Finnish": dictionary[word]
        }
        return jsonify(result)

    else:
        return jsonify({"error": "Word not found"}), 404


@app.route('/add')
def add_word():
    en = request.args.get("en")
    fi = request.args.get("fi")

    if not en or not fi:
        return jsonify({"error": "Missing English or Finnish word"}), 400

    en = en.strip().lower()
    fi = fi.strip()

    if not en or not fi:
        return jsonify({"error": "Missing English or Finnish word"}), 400

    dictionary[en] = fi

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(dictionary, file, ensure_ascii=False, indent=2)

    return jsonify({
        "English": en,
        "Finnish": fi
    })


@app.route('/words')
def words():
    return jsonify(list(dictionary.keys()))


if __name__ == '__main__':
    app.run(debug=True, port=3000)
