from flask import Flask, request, jsonify
from flask_cors import CORS


app = Flask(__name__)
CORS(app)  # Allows frontend to make requests

crossword = [
    ['C', 'A', 'T', 'L', 'P', 'X', 'S', 'U', 'N', 'D'],
    ['M', 'O', 'R', 'E', 'Z', 'Q', 'A', 'B', 'A', 'V'],
    ['D', 'O', 'G', 'S', 'N', 'T', 'R', 'E', 'E', 'K'],
    ['J', 'H', 'A', 'W', 'U', 'I', 'M', 'X', 'E', 'Y'],
    ['V', 'F', 'T', 'C', 'O', 'G', 'P', 'H', 'A', 'T'],
    ['Y', 'B', 'O', 'O', 'K', 'S', 'R', 'U', 'I', 'W'],
    ['U', 'N', 'A', 'B', 'Y', 'H', 'O', 'U', 'S', 'E'],
    ['B', 'I', 'R', 'D', 'T', 'L', 'N', 'O', 'N', 'C'],
    ['X', 'W', 'N', 'O', 'M', 'A', 'P', 'R', 'D', 'J'],
    ['Q', 'G', 'K', 'I', 'T', 'E', 'F', 'L', 'O', 'S']
]

directions = [(0, 1), (1, 0), (0, -1), (-1, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)]


def search_word(word, grid=None):
    """Return the positions of ``word`` in ``grid`` (all 8 directions).

    Works for any rectangular grid, not just the built-in 10x10 one, and
    returns no positions for an empty word instead of raising IndexError.
    """
    grid = crossword if grid is None else grid
    if not word or not grid:
        return {"word": word, "positions": []}

    rows = len(grid)
    for r in range(rows):
        for c in range(len(grid[r])):
            if grid[r][c] == word[0]:
                for dr, dc in directions:
                    path = []
                    nr, nc = r, c
                    for i in range(len(word)):
                        if 0 <= nr < rows and 0 <= nc < len(grid[nr]) and grid[nr][nc] == word[i]:
                            path.append((nr, nc))
                            nr += dr
                            nc += dc
                        else:
                            break
                    if len(path) == len(word):
                        return {"word": word, "positions": path}
    return {"word": word, "positions": []}


@app.route('/', methods=['GET'])
def home():
    return jsonify({"message": "Welcome to Crossworder101 API! Use POST to find words."})


@app.route('/find', methods=['POST'])
def find():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Request body must be JSON, e.g. {\"word\": \"CAT\"}"}), 400

    word = data.get("word")
    if not isinstance(word, str) or not word.strip():
        return jsonify({"error": "'word' is required and must be a non-empty string"}), 400

    word = word.strip().upper()
    if not word.isalpha():
        return jsonify({"error": "'word' must contain letters only"}), 400

    return jsonify(search_word(word))


if __name__ == '__main__':
    app.run(debug=True)
