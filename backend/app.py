
from flask import Flask, request, jsonify
from flask_cors import CORS
from sqlalchemy import inspect, text, or_, and_
from werkzeug.security import generate_password_hash, check_password_hash

from yalla_match_skill import predict_player_skill
from models import db, Player, Match, MatchPlayer, PlayerRating, FriendRequest

app = Flask(__name__)
CORS(app)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///yalla_match.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)


@app.route("/")
def home():
    return jsonify({
        "message": "Yalla Match ML API is running",
        "database": "Connected"
    })


# =========================
# USER REGISTER
# =========================

@app.route("/register", methods=["POST"])
def register():
    try:
        data = request.get_json() or {}

        name = (data.get("name") or "").strip()
        email = (data.get("email") or "").strip().lower()
        phone = (data.get("phone") or "").strip()
        password = data.get("password") or ""

        if not name or not email or not phone or not password:
            return jsonify({
                "success": False,
                "message": "Please fill in all fields."
            }), 400

        if len(password) < 6:
            return jsonify({
                "success": False,
                "message": "Password must be at least 6 characters."
            }), 400

        if Player.query.filter_by(email=email).first():
            return jsonify({
                "success": False,
                "message": "This email is already registered."
            }), 409

        new_player = Player(
            name=name,
            email=email,
            phone=phone,
            password=generate_password_hash(password),
            location="Damietta, Egypt",
            position="Midfielder",
            skill=50
        )

        db.session.add(new_player)
        db.session.commit()

        return jsonify({
            "success": True,
            "message": "Account created successfully.",
            "user": {
                "id": new_player.id,
                "name": new_player.name,
                "email": new_player.email,
                "phone": new_player.phone,
                "location": new_player.location,
                "position": new_player.position,
                "bio": new_player.bio,
                "skill": new_player.skill
            }
        }), 201

    except Exception:
        db.session.rollback()
        return jsonify({
            "success": False,
            "message": "Could not create account."
        }), 500


# =========================
# USER LOGIN
# =========================

@app.route("/login", methods=["POST"])
def login():
    data = request.get_json() or {}

    email = (data.get("email") or "").strip().lower()
    password = data.get("password") or ""

    if not email or not password:
        return jsonify({
            "success": False,
            "message": "Please enter your email and password."
        }), 400

    player = Player.query.filter_by(email=email).first()

    if not player or not check_password_hash(player.password, password):
        return jsonify({
            "success": False,
            "message": "Invalid email or password."
        }), 401

    return jsonify({
        "success": True,
        "message": "Login successful.",
        "user": {
            "id": player.id,
            "name": player.name,
            "email": player.email,
            "phone": player.phone,
            "location": player.location,
            "position": player.position,
            "bio": player.bio,
            "skill": player.skill
        }
    }), 200


# UPDATE USER PROFILE
@app.route("/players/<int:player_id>", methods=["PUT"])
def update_player(player_id):
    try:
        data = request.get_json() or {}
        player = db.session.get(Player, player_id)

        if not player:
            return jsonify({
                "success": False,
                "message": "Player not found."
            }), 404

        name = (data.get("name") or "").strip()
        email = (data.get("email") or "").strip().lower()

        if not name or not email:
            return jsonify({
                "success": False,
                "message": "Name and email are required."
            }), 400

        existing = Player.query.filter(
            Player.email == email,
            Player.id != player_id
        ).first()

        if existing:
            return jsonify({
                "success": False,
                "message": "This email is already used by another account."
            }), 409

        try:
            skill = float(data.get("skill", player.skill or 50))
        except (TypeError, ValueError):
            return jsonify({
                "success": False,
                "message": "Invalid skill value."
            }), 400

        player.name = name
        player.email = email
        player.phone = (data.get("phone") or "").strip()
        player.location = (data.get("location") or "").strip() or "Damietta, Egypt"
        player.position = (data.get("position") or "").strip() or "Midfielder"
        player.bio = (data.get("bio") or "").strip()
        player.skill = min(100, max(0, skill))

        db.session.commit()

        return jsonify({
            "success": True,
            "message": "Profile updated successfully.",
            "user": {
                "id": player.id,
                "name": player.name,
                "email": player.email,
                "phone": player.phone,
                "location": player.location,
                "position": player.position,
                "bio": player.bio,
                "skill": player.skill
            }
        }), 200

    except Exception:
        db.session.rollback()
        return jsonify({
            "success": False,
            "message": "Could not update profile."
        }), 500


# =========================
# FORMAT MATCH DATA
# =========================

def serialize_match(match):
    joined_records = MatchPlayer.query.filter_by(
        match_id=match.id
    ).all()

    players = []

    for record in joined_records:
        player = db.session.get(Player, record.player_id)

        if player:
            players.append({
                "id": player.id,
                "name": player.name,
                "position": player.position or "Player",
                "skill": player.skill or 50,
                "avatar": player.name[0].upper(),
                "isFriend": False
            })

    organizer = db.session.get(Player, match.organizer_id)

    return {
        "id": match.id,
        "title": match.title,
        "location": match.location,
        "pitchName": match.pitch_name,
        "date": match.date,
        "dateValue": match.date,
        "time": match.time,
        "timeValue": match.time,
        "playersJoined": len(players),
        "maxPlayers": match.max_players,
        "players": players,
        "level": match.level,
        "format": match.format,
        "price": match.price,
        "description": match.description,
        "organizer": organizer.name if organizer else "Player",
        "organizerId": match.organizer_id,
        "status": match.status,
        "teamA": [],
        "teamB": []
    }


# =========================
# CREATE MATCH
# =========================

@app.route("/matches", methods=["POST"])
def create_match():
    try:
        data = request.get_json() or {}

        title = (data.get("title") or "").strip()
        location = (data.get("location") or "").strip()
        pitch_name = (data.get("pitch_name") or "").strip()
        date = (data.get("date") or "").strip()
        time = (data.get("time") or "").strip()
        description = (data.get("description") or "").strip()

        organizer_id = data.get("organizer_id")

        if not all([
            title, location, pitch_name,
            date, time, description, organizer_id
        ]):
            return jsonify({
                "success": False,
                "message": "Please fill in all required fields."
            }), 400

        organizer = db.session.get(Player, organizer_id)

        if not organizer:
            return jsonify({
                "success": False,
                "message": "Organizer account was not found."
            }), 404

        max_players = int(data.get("max_players", 10))
        price = float(data.get("price", 0))

        if max_players < 2 or price < 0:
            return jsonify({
                "success": False,
                "message": "Invalid player count or price."
            }), 400

        new_match = Match(
            title=title,
            location=location,
            pitch_name=pitch_name,
            date=date,
            time=time,
            level=data.get("level", "Beginner"),
            format=data.get("format", "5 vs 5"),
            max_players=max_players,
            price=price,
            description=description,
            organizer_id=organizer.id,
            status="Open"
        )

        db.session.add(new_match)
        db.session.flush()

        organizer_entry = MatchPlayer(
            match_id=new_match.id,
            player_id=organizer.id
        )

        db.session.add(organizer_entry)
        db.session.commit()

        return jsonify({
            "success": True,
            "message": "Match created successfully.",
            "match": serialize_match(new_match)
        }), 201

    except (ValueError, TypeError):
        db.session.rollback()
        return jsonify({
            "success": False,
            "message": "Invalid match data."
        }), 400

    except Exception:
        db.session.rollback()
        return jsonify({
            "success": False,
            "message": "Could not create match."
        }), 500


# =========================
# GET ALL MATCHES
# =========================

@app.route("/matches", methods=["GET"])
def get_matches():
    try:
        matches = Match.query.order_by(Match.id.desc()).all()

        return jsonify({
            "success": True,
            "matches": [
                serialize_match(match) for match in matches
            ]
        }), 200

    except Exception:
        return jsonify({
            "success": False,
            "message": "Could not load matches."
        }), 500


# =========================
# JOIN MATCH
# =========================

@app.route("/matches/<int:match_id>/join", methods=["POST"])
def join_match(match_id):
    try:
        data = request.get_json() or {}
        player_id = data.get("player_id")

        if not player_id:
            return jsonify({
                "success": False,
                "message": "Player ID is required."
            }), 400

        try:
            player_id = int(player_id)
        except (ValueError, TypeError):
            return jsonify({
                "success": False,
                "message": "Invalid player ID."
            }), 400

        match = db.session.get(Match, match_id)

        if not match:
            return jsonify({
                "success": False,
                "message": "Match not found."
            }), 404

        player = db.session.get(Player, player_id)

        if not player:
            return jsonify({
                "success": False,
                "message": "Player account not found."
            }), 404

        existing_entry = MatchPlayer.query.filter_by(
            match_id=match_id,
            player_id=player_id
        ).first()

        if existing_entry:
            return jsonify({
                "success": False,
                "message": "You have already joined this match."
            }), 409

        current_players = MatchPlayer.query.filter_by(
            match_id=match_id
        ).count()

        if current_players >= match.max_players:
            match.status = "Full"
            db.session.commit()

            return jsonify({
                "success": False,
                "message": "This match is already full."
            }), 409

        new_entry = MatchPlayer(
            match_id=match_id,
            player_id=player_id
        )

        db.session.add(new_entry)

        if current_players + 1 >= match.max_players:
            match.status = "Full"
        else:
            match.status = "Open"

        db.session.commit()

        return jsonify({
            "success": True,
            "message": "You joined the match successfully.",
            "match": serialize_match(match)
        }), 200

    except Exception:
        db.session.rollback()
        return jsonify({
            "success": False,
            "message": "Could not join this match."
        }), 500


# =========================
# LEAVE MATCH
# =========================

@app.route("/matches/<int:match_id>/join", methods=["DELETE"])
def leave_match(match_id):
    try:
        data = request.get_json() or {}
        player_id = data.get("player_id")

        if not player_id:
            return jsonify({
                "success": False,
                "message": "Player ID is required."
            }), 400

        try:
            player_id = int(player_id)
        except (ValueError, TypeError):
            return jsonify({
                "success": False,
                "message": "Invalid player ID."
            }), 400

        match = db.session.get(Match, match_id)

        if not match:
            return jsonify({
                "success": False,
                "message": "Match not found."
            }), 404

        if match.status.lower() == "completed":
            return jsonify({
                "success": False,
                "message": "This match has been completed."
            }), 400

        if match.organizer_id == player_id:
            return jsonify({
                "success": False,
                "message": "The organizer cannot leave their own match."
            }), 403

        entry = MatchPlayer.query.filter_by(
            match_id=match_id,
            player_id=player_id
        ).first()

        if not entry:
            return jsonify({
                "success": False,
                "message": "You have not joined this match."
            }), 404

        db.session.delete(entry)

        remaining_players = MatchPlayer.query.filter_by(
            match_id=match_id
        ).count() - 1

        if remaining_players < match.max_players:
            match.status = "Open"

        db.session.commit()

        return jsonify({
            "success": True,
            "message": "You left the match successfully.",
            "match": serialize_match(match)
        }), 200

    except Exception:
        db.session.rollback()
        return jsonify({
            "success": False,
            "message": "Could not leave this match."
        }), 500


# =========================
# END MATCH
# =========================

@app.route("/matches/<int:match_id>/end", methods=["POST"])
def end_match(match_id):
    try:
        data = request.get_json() or {}
        organizer_id = data.get("organizer_id")

        if not organizer_id:
            return jsonify({
                "success": False,
                "message": "Organizer ID is required."
            }), 400

        match = db.session.get(Match, match_id)

        if not match:
            return jsonify({
                "success": False,
                "message": "Match not found."
            }), 404

        if int(organizer_id) != match.organizer_id:
            return jsonify({
                "success": False,
                "message": "Only the organizer can end this match."
            }), 403

        if match.status.lower() == "completed":
            return jsonify({
                "success": False,
                "message": "This match is already completed."
            }), 400

        match.status = "Completed"
        db.session.commit()

        return jsonify({
            "success": True,
            "message": "Match completed successfully.",
            "match": serialize_match(match)
        }), 200

    except (ValueError, TypeError):
        return jsonify({
            "success": False,
            "message": "Invalid organizer ID."
        }), 400

    except Exception:
        db.session.rollback()
        return jsonify({
            "success": False,
            "message": "Could not end this match."
        }), 500


# =========================
# RATE PLAYER
# =========================

@app.route("/matches/<int:match_id>/rate", methods=["POST"])
def rate_player(match_id):
    try:
        data = request.get_json() or {}

        from_player_id = int(data.get("from_player_id"))
        to_player_id = int(data.get("to_player_id"))

        criteria = [
            "passing",
            "shooting",
            "teamwork",
            "ball_control",
            "sportsmanship"
        ]

        scores = {}

        for criterion in criteria:
            score = int(data.get(criterion))

            if score < 1 or score > 5:
                return jsonify({
                    "success": False,
                    "message": "Ratings must be between 1 and 5."
                }), 400

            scores[criterion] = score

        match = db.session.get(Match, match_id)

        if not match:
            return jsonify({
                "success": False,
                "message": "Match not found."
            }), 404

        if match.status.lower() != "completed":
            return jsonify({
                "success": False,
                "message": "You can only rate players after the match is completed."
            }), 400

        if from_player_id == to_player_id:
            return jsonify({
                "success": False,
                "message": "You cannot rate yourself."
            }), 400

        from_entry = MatchPlayer.query.filter_by(
            match_id=match_id,
            player_id=from_player_id
        ).first()

        to_entry = MatchPlayer.query.filter_by(
            match_id=match_id,
            player_id=to_player_id
        ).first()

        if not from_entry or not to_entry:
            return jsonify({
                "success": False,
                "message": "Both players must have joined this match."
            }), 403

        existing_rating = PlayerRating.query.filter_by(
            match_id=match_id,
            from_player_id=from_player_id,
            to_player_id=to_player_id
        ).first()

        if existing_rating:
            return jsonify({
                "success": False,
                "message": "You have already rated this player."
            }), 409

        rating = PlayerRating(
            match_id=match_id,
            from_player_id=from_player_id,
            to_player_id=to_player_id,
            **scores
        )

        db.session.add(rating)
        db.session.commit()

        return jsonify({
            "success": True,
            "message": "Player rated successfully."
        }), 201

    except (ValueError, TypeError):
        db.session.rollback()
        return jsonify({
            "success": False,
            "message": "Invalid rating data."
        }), 400

    except Exception:
        db.session.rollback()
        return jsonify({
            "success": False,
            "message": "Could not save player rating."
        }), 500


# =========================
# GET PLAYER RATINGS
# =========================

@app.route("/matches/<int:match_id>/ratings/<int:player_id>", methods=["GET"])
def get_player_ratings(match_id, player_id):
    try:
        ratings = PlayerRating.query.filter_by(
            match_id=match_id,
            to_player_id=player_id
        ).all()

        return jsonify({
            "success": True,
            "ratings": [
                {
                    "id": rating.id,
                    "from_player_id": rating.from_player_id,
                    "to_player_id": rating.to_player_id,
                    "passing": rating.passing,
                    "shooting": rating.shooting,
                    "teamwork": rating.teamwork,
                    "ball_control": rating.ball_control,
                    "sportsmanship": rating.sportsmanship
                }
                for rating in ratings
            ]
        }), 200

    except Exception:
        return jsonify({
            "success": False,
            "message": "Could not load player ratings."
        }), 500


# =========================
# FRIENDS SYSTEM
# =========================

def serialize_player(player):
    return {
        "id": player.id,
        "name": player.name,
        "email": player.email,
        "position": player.position or "Football Player",
        "location": player.location,
        "skill": player.skill
    }


# GET ALL PLAYERS
@app.route("/players", methods=["GET"])
def get_players():
    try:
        players = Player.query.order_by(Player.name.asc()).all()

        return jsonify({
            "success": True,
            "players": [serialize_player(player) for player in players]
        }), 200

    except Exception:
        return jsonify({
            "success": False,
            "message": "Could not load players."
        }), 500


# GET FRIENDS AND REQUESTS
@app.route("/friends/<int:player_id>", methods=["GET"])
def get_friends(player_id):
    try:
        player = db.session.get(Player, player_id)

        if not player:
            return jsonify({
                "success": False,
                "message": "Player not found."
            }), 404

        all_requests = FriendRequest.query.filter(
            or_(
                FriendRequest.sender_id == player_id,
                FriendRequest.receiver_id == player_id
            )
        ).all()

        friends = []
        received_requests = []
        sent_requests = []

        for item in all_requests:

            if item.status == "accepted":
                friend_id = (
                    item.receiver_id
                    if item.sender_id == player_id
                    else item.sender_id
                )

                friend = db.session.get(Player, friend_id)

                if friend:
                    friends.append(serialize_player(friend))

            elif item.status == "pending":

                if item.receiver_id == player_id:
                    sender = db.session.get(Player, item.sender_id)

                    received_requests.append({
                        "id": item.id,
                        "fromId": item.sender_id,
                        "toId": item.receiver_id,
                        "status": item.status,
                        "user": serialize_player(sender) if sender else None
                    })

                elif item.sender_id == player_id:
                    receiver = db.session.get(Player, item.receiver_id)

                    sent_requests.append({
                        "id": item.id,
                        "fromId": item.sender_id,
                        "toId": item.receiver_id,
                        "status": item.status,
                        "user": serialize_player(receiver) if receiver else None
                    })

        return jsonify({
            "success": True,
            "friends": friends,
            "received_requests": received_requests,
            "sent_requests": sent_requests
        }), 200

    except Exception:
        return jsonify({
            "success": False,
            "message": "Could not load friends."
        }), 500


# SEND FRIEND REQUEST
@app.route("/friends/requests", methods=["POST"])
def send_friend_request():
    try:
        data = request.get_json() or {}

        sender_id = int(data.get("sender_id"))
        receiver_id = int(data.get("receiver_id"))

        if sender_id == receiver_id:
            return jsonify({
                "success": False,
                "message": "You cannot send a request to yourself."
            }), 400

        sender = db.session.get(Player, sender_id)
        receiver = db.session.get(Player, receiver_id)

        if not sender or not receiver:
            return jsonify({
                "success": False,
                "message": "Player not found."
            }), 404

        existing = FriendRequest.query.filter(
            or_(
                and_(
                    FriendRequest.sender_id == sender_id,
                    FriendRequest.receiver_id == receiver_id
                ),
                and_(
                    FriendRequest.sender_id == receiver_id,
                    FriendRequest.receiver_id == sender_id
                )
            )
        ).first()

        if existing:
            if existing.status == "accepted":
                return jsonify({
                    "success": False,
                    "message": "You are already friends."
                }), 409

            if existing.status == "pending":
                return jsonify({
                    "success": False,
                    "message": "A friend request already exists."
                }), 409

            existing.sender_id = sender_id
            existing.receiver_id = receiver_id
            existing.status = "pending"

        else:
            new_request = FriendRequest(
                sender_id=sender_id,
                receiver_id=receiver_id,
                status="pending"
            )

            db.session.add(new_request)

        db.session.commit()

        return jsonify({
            "success": True,
            "message": "Friend request sent successfully."
        }), 201

    except (ValueError, TypeError):
        db.session.rollback()
        return jsonify({
            "success": False,
            "message": "Invalid player IDs."
        }), 400

    except Exception:
        db.session.rollback()
        return jsonify({
            "success": False,
            "message": "Could not send friend request."
        }), 500


# ACCEPT FRIEND REQUEST
@app.route("/friends/requests/<int:request_id>/accept", methods=["POST"])
def accept_friend_request(request_id):
    try:
        data = request.get_json() or {}
        player_id = int(data.get("player_id"))

        friend_request = db.session.get(FriendRequest, request_id)

        if not friend_request:
            return jsonify({
                "success": False,
                "message": "Friend request not found."
            }), 404

        if friend_request.receiver_id != player_id:
            return jsonify({
                "success": False,
                "message": "You cannot accept this request."
            }), 403

        if friend_request.status != "pending":
            return jsonify({
                "success": False,
                "message": "This request is no longer pending."
            }), 400

        friend_request.status = "accepted"
        db.session.commit()

        return jsonify({
            "success": True,
            "message": "Friend request accepted."
        }), 200

    except (ValueError, TypeError):
        db.session.rollback()
        return jsonify({
            "success": False,
            "message": "Invalid player ID."
        }), 400

    except Exception:
        db.session.rollback()
        return jsonify({
            "success": False,
            "message": "Could not accept friend request."
        }), 500


# REJECT FRIEND REQUEST
@app.route("/friends/requests/<int:request_id>/reject", methods=["POST"])
def reject_friend_request(request_id):
    try:
        data = request.get_json() or {}
        player_id = int(data.get("player_id"))

        friend_request = db.session.get(FriendRequest, request_id)

        if not friend_request:
            return jsonify({
                "success": False,
                "message": "Friend request not found."
            }), 404

        if friend_request.receiver_id != player_id:
            return jsonify({
                "success": False,
                "message": "You cannot reject this request."
            }), 403

        if friend_request.status != "pending":
            return jsonify({
                "success": False,
                "message": "This request is no longer pending."
            }), 400

        friend_request.status = "rejected"
        db.session.commit()

        return jsonify({
            "success": True,
            "message": "Friend request rejected."
        }), 200

    except (ValueError, TypeError):
        db.session.rollback()
        return jsonify({
            "success": False,
            "message": "Invalid player ID."
        }), 400

    except Exception:
        db.session.rollback()
        return jsonify({
            "success": False,
            "message": "Could not reject friend request."
        }), 500


# =========================
# ML SKILL PREDICTION
# =========================

@app.route("/predict-skill", methods=["POST"])
def predict_skill():
    try:
        player_skills = request.get_json()

        if not player_skills:
            return jsonify({
                "error": "No player data provided"
            }), 400

        score = predict_player_skill(player_skills)

        return jsonify({
            "success": True,
            "skill_score": score
        })

    except ValueError as error:
        return jsonify({
            "success": False,
            "error": str(error)
        }), 400

    except Exception:
        return jsonify({
            "success": False,
            "error": "An unexpected error occurred."
        }), 500


# =========================
# DATABASE SETUP AND MIGRATION
# =========================

with app.app_context():
    db.create_all()

    player_columns = {
        column["name"]
        for column in inspect(db.engine).get_columns("player")
    }

    if "phone" not in player_columns:
        db.session.execute(
            text("ALTER TABLE player ADD COLUMN phone VARCHAR(30)")
        )

    if "location" not in player_columns:
        db.session.execute(
            text("ALTER TABLE player ADD COLUMN location VARCHAR(150)")
        )

    if "bio" not in player_columns:
        db.session.execute(
            text("ALTER TABLE player ADD COLUMN bio TEXT")
        )

    match_columns = {
        column["name"]
        for column in inspect(db.engine).get_columns("match")
    }

    if "pitch_name" not in match_columns:
        db.session.execute(
            text("ALTER TABLE 'match' ADD COLUMN pitch_name VARCHAR(150)")
        )

    db.session.commit()

    print("Database tables are ready!")


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True, port=5000)
