"""
Database models for CMD Master.
"""
from datetime import datetime
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

from app import db


class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(32), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)

    level = db.Column(db.Integer, default=1, nullable=False)
    xp = db.Column(db.Integer, default=0, nullable=False)
    total_points = db.Column(db.Integer, default=0, nullable=False)

    best_wpm = db.Column(db.Float, default=0.0, nullable=False)
    best_accuracy = db.Column(db.Float, default=0.0, nullable=False)

    bio = db.Column(db.String(280), default="", nullable=False)
    sound_enabled = db.Column(db.Boolean, default=True, nullable=False)

    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    sessions = db.relationship(
        "TypingSession", backref="user", lazy="dynamic", cascade="all, delete-orphan"
    )
    achievements = db.relationship(
        "UserAchievement", backref="user", lazy="dynamic", cascade="all, delete-orphan"
    )

    def set_password(self, raw_password):
        self.password_hash = generate_password_hash(raw_password)

    def check_password(self, raw_password):
        return check_password_hash(self.password_hash, raw_password)

    def total_commands_typed(self):
        total = 0
        for s in self.sessions:
            total += (s.correct_commands or 0) + (s.wrong_commands or 0)
        return total

    def xp_for_next_level(self):
        from app.services import xp_required_for_level
        return xp_required_for_level(self.level + 1)

    def to_public_dict(self):
        return {
            "id": self.id,
            "username": self.username,
            "level": self.level,
            "xp": self.xp,
            "total_points": self.total_points,
            "best_wpm": round(self.best_wpm, 2),
            "best_accuracy": round(self.best_accuracy, 2),
        }

    def __repr__(self):
        return f"<User {self.username}>"


class TypingSession(db.Model):
    __tablename__ = "sessions"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False, index=True)

    mode = db.Column(db.String(32), nullable=False)          # beginner, networking, mixed...
    time_limit = db.Column(db.Integer, nullable=False)        # seconds, 0 = unlimited
    duration = db.Column(db.Float, nullable=False)            # actual seconds elapsed

    score = db.Column(db.Integer, default=0, nullable=False)
    accuracy = db.Column(db.Float, default=0.0, nullable=False)
    wpm = db.Column(db.Float, default=0.0, nullable=False)
    cpm = db.Column(db.Float, default=0.0, nullable=False)

    mistakes = db.Column(db.Integer, default=0, nullable=False)
    correct_commands = db.Column(db.Integer, default=0, nullable=False)
    wrong_commands = db.Column(db.Integer, default=0, nullable=False)

    xp_earned = db.Column(db.Integer, default=0, nullable=False)
    date = db.Column(db.DateTime, default=datetime.utcnow, nullable=False, index=True)

    def to_dict(self):
        return {
            "id": self.id,
            "mode": self.mode,
            "time_limit": self.time_limit,
            "duration": round(self.duration, 2),
            "score": self.score,
            "accuracy": round(self.accuracy, 2),
            "wpm": round(self.wpm, 2),
            "cpm": round(self.cpm, 2),
            "mistakes": self.mistakes,
            "correct_commands": self.correct_commands,
            "wrong_commands": self.wrong_commands,
            "xp_earned": self.xp_earned,
            "date": self.date.strftime("%Y-%m-%d %H:%M"),
        }


class Achievement(db.Model):
    __tablename__ = "achievements"

    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(64), unique=True, nullable=False)
    title = db.Column(db.String(80), nullable=False)
    description = db.Column(db.String(200), nullable=False)
    icon = db.Column(db.String(8), nullable=False, default="🏆")
    xp_reward = db.Column(db.Integer, default=0, nullable=False)


class UserAchievement(db.Model):
    __tablename__ = "user_achievements"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False, index=True)
    achievement_id = db.Column(db.Integer, db.ForeignKey("achievements.id"), nullable=False)
    earned_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    achievement = db.relationship("Achievement")

    __table_args__ = (db.UniqueConstraint("user_id", "achievement_id", name="uq_user_achievement"),)
