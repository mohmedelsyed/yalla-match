
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Player(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    phone = db.Column(db.String(30))
    location = db.Column(db.String(150), default="Damietta, Egypt")
    position = db.Column(db.String(50), default="Midfielder")
    bio = db.Column(db.Text, default="Football lover. Always ready for a new challenge!")
    skill = db.Column(db.Float, default=50)


class Match(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    location = db.Column(db.String(150))
    pitch_name = db.Column(db.String(150))
    date = db.Column(db.String(50))
    time = db.Column(db.String(50))
    level = db.Column(db.String(50))
    format = db.Column(db.String(50))
    max_players = db.Column(db.Integer, default=10)
    price = db.Column(db.Float, default=0)
    description = db.Column(db.Text)
    organizer_id = db.Column(db.Integer, db.ForeignKey("player.id"), nullable=False)
    status = db.Column(db.String(30), default="upcoming")


class MatchPlayer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    match_id = db.Column(db.Integer, db.ForeignKey("match.id"), nullable=False)
    player_id = db.Column(db.Integer, db.ForeignKey("player.id"), nullable=False)


class PlayerRating(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    match_id = db.Column(db.Integer, db.ForeignKey("match.id"), nullable=False)
    from_player_id = db.Column(db.Integer, db.ForeignKey("player.id"), nullable=False)
    to_player_id = db.Column(db.Integer, db.ForeignKey("player.id"), nullable=False)
    passing = db.Column(db.Integer, nullable=False)
    shooting = db.Column(db.Integer, nullable=False)
    teamwork = db.Column(db.Integer, nullable=False)
    ball_control = db.Column(db.Integer, nullable=False)
    sportsmanship = db.Column(db.Integer, nullable=False)


class FriendRequest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    sender_id = db.Column(db.Integer, db.ForeignKey("player.id"), nullable=False)
    receiver_id = db.Column(db.Integer, db.ForeignKey("player.id"), nullable=False)
    status = db.Column(db.String(20), default="pending", nullable=False)
