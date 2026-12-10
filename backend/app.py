
from flask import Flask, request, jsonify
from flask_cors import CORS
from calcul import resoudre_equation

app = Flask(__name__)
CORS(app)


@app.route("/api/calculer", methods=["POST"])
def calculer():
    """Reçoit les coefficients et retourne les résultats."""

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "error": "Données JSON invalides."
        }), 400

    try:
        a = data["a"]
        b = data["b"]
        c = data["c"]

        resultat = resoudre_equation(a, b, c)

        return jsonify(resultat), 200

    except KeyError:
        return jsonify({
            "error": "Les coefficients a, b et c sont obligatoires."
        }), 400

    except ValueError as error:
        return jsonify({
            "error": str(error)
        }), 400


if __name__ == "__main__":
    app.run(port=5000)
