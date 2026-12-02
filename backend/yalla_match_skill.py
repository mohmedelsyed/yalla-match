"""
yalla_match_skill.py - Standalone skill-score function for Yalla Match.

ONE FILE. Pure Python. No scikit-learn, no joblib, no model file, no dataset.

The numbers below (weights, intercept, star scale) were taken from the trained
Linear Regression model (FIFA 23 data, 18,420 players, MAE 2.60, R2 0.759).
The results are identical to the full ML project.

Usage:
    from yalla_match_skill import predict_player_skill

    score = predict_player_skill({
        "pace": 4, "shooting": 3, "passing": 4,
        "dribbling": 5, "defending": 2, "physical": 4,
    })
    # -> 74.5   (estimated Overall rating, roughly on a 47-91 scale)

Input : six ratings from 1 to 5 stars (numbers, 1 and 5 allowed, decimals allowed).
Output: a float (the estimated skill score).
Errors: raises ValueError with a clear message for bad input.
"""

import math
from numbers import Real

FEATURES = ["pace", "shooting", "passing", "dribbling", "defending", "physical"]

# Trained Linear Regression: Overall = INTERCEPT + sum(weight * stat)
WEIGHTS = {
    "pace": 0.016157582114099064,
    "shooting": 0.04479730806183299,
    "passing": 0.05652381107953782,
    "dribbling": 0.3850059705601041,
    "defending": 0.10509200690916184,
    "physical": 0.2705126262543859,
}
INTERCEPT = 11.940603652345338

# 1 star -> "low", 5 stars -> "high" (1st / 99th percentile of the FIFA stats)
STAR_SCALE = {
    "pace": (36.0, 90.0),
    "shooting": (24.0, 79.0),
    "passing": (34.0, 80.0),
    "dribbling": (38.0, 83.0),
    "defending": (19.0, 79.0),
    "physical": (41.0, 83.0),
}


def predict_player_skill(player_skills):
    """Return the estimated Overall rating (float) from six 1-5 star ratings."""
    if not isinstance(player_skills, dict):
        raise ValueError("player_skills must be a dict like {'pace': 4, 'shooting': 3, ...}")

    ratings = {str(k).strip().lower(): v for k, v in player_skills.items()}
    missing = [f for f in FEATURES if f not in ratings]
    unknown = [k for k in ratings if k not in FEATURES]
    if missing:
        raise ValueError(f"Missing skill rating(s): {', '.join(missing)}")
    if unknown:
        raise ValueError(f"Unknown skill(s): {', '.join(unknown)}. Allowed: {', '.join(FEATURES)}")

    score = INTERCEPT
    for name in FEATURES:
        stars = ratings[name]
        if isinstance(stars, bool) or not isinstance(stars, Real) or math.isnan(stars):
            raise ValueError(f"'{name}' must be a number between 1 and 5, got {stars!r}")
        if not 1 <= stars <= 5:
            raise ValueError(f"'{name}' must be between 1 and 5 stars, got {stars}")
        low, high = STAR_SCALE[name]
        stat = low + (stars - 1) / 4 * (high - low)   # stars -> FIFA-scale value
        score += WEIGHTS[name] * stat
    return round(float(score), 2)


# ----------------------------------------------------------------------
# Optional: web endpoint examples (the web developer can delete this part)
# ----------------------------------------------------------------------
# Flask:
#   from flask import Flask, request, jsonify
#   app = Flask(__name__)
#   @app.post("/predict-skill")
#   def predict():
#       try:
#           return jsonify(score=predict_player_skill(request.get_json()))
#       except ValueError as e:
#           return jsonify(error=str(e)), 400
#
# Test from the terminal:  python yalla_match_skill.py
if __name__ == "__main__":
    print(predict_player_skill({"pace": 4, "shooting": 3, "passing": 4,
                                "dribbling": 5, "defending": 2, "physical": 4}))
