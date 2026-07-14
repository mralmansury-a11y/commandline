"""
Business logic services: XP/level calculations, achievement evaluation and seeding.
"""
from flask import current_app
from app import db
from app.models import Achievement, UserAchievement

# Achievement catalogue. "code" must stay stable since it is used to look up rows.
ACHIEVEMENT_CATALOG = [
    {"code": "first_win", "title": "First Win", "description": "Complete your first typing session.", "icon": "🎯", "xp_reward": 20},
    {"code": "perfect_accuracy", "title": "100% Accuracy", "description": "Finish a session with perfect accuracy.", "icon": "💯", "xp_reward": 50},
    {"code": "speed_100", "title": "100 WPM", "description": "Reach 100 words per minute in a session.", "icon": "⚡", "xp_reward": 75},
    {"code": "commands_500", "title": "500 Commands", "description": "Type 500 commands correctly in total.", "icon": "🔥", "xp_reward": 60},
    {"code": "commands_1000", "title": "1000 Commands", "description": "Type 1000 commands correctly in total.", "icon": "🏅", "xp_reward": 120},
    {"code": "networking_expert", "title": "Networking Expert", "description": "Complete 20 networking sessions.", "icon": "🌐", "xp_reward": 80},
    {"code": "server_expert", "title": "Server Expert", "description": "Complete 20 Windows Server sessions.", "icon": "🖥️", "xp_reward": 80},
    {"code": "cmd_master", "title": "CMD Master", "description": "Reach level 50.", "icon": "👑", "xp_reward": 200},
]


def seed_achievements():
    """Insert the achievement catalogue into the database if not already present."""
    existing_codes = {a.code for a in Achievement.query.all()}
    changed = False
    for item in ACHIEVEMENT_CATALOG:
        if item["code"] not in existing_codes:
            db.session.add(Achievement(**item))
            changed = True
    if changed:
        db.session.commit()


def xp_required_for_level(level):
    """XP required to reach the given level, using exponential growth from config."""
    base = current_app.config["XP_PER_LEVEL_BASE"]
    growth = current_app.config["XP_PER_LEVEL_GROWTH"]
    level = max(1, level)
    return int(base * (growth ** (level - 1)))


def level_from_total_xp(total_xp):
    """Derive the current level from a cumulative XP total."""
    max_level = current_app.config["MAX_LEVEL"]
    level = 1
    remaining = total_xp
    while level < max_level:
        needed = xp_required_for_level(level + 1)
        if remaining < needed:
            break
        level += 1
    return level


def compute_session_xp(correct_commands, accuracy):
    """Calculate XP earned for one session."""
    per_command = current_app.config["XP_PER_CORRECT_COMMAND"]
    xp = correct_commands * per_command
    if accuracy >= current_app.config["XP_ACCURACY_BONUS_THRESHOLD"]:
        xp += correct_commands * current_app.config["XP_ACCURACY_BONUS"]
    return xp


def apply_session_rewards(user, session_result):
    """Update a user's XP/level/best-stats after a session and return newly earned achievements."""
    xp_earned = compute_session_xp(session_result["correct_commands"], session_result["accuracy"])
    session_result["xp_earned"] = xp_earned

    user.xp += xp_earned
    user.total_points += session_result["score"]
    user.level = level_from_total_xp(user.xp)

    if session_result["wpm"] > user.best_wpm:
        user.best_wpm = session_result["wpm"]
    if session_result["accuracy"] > user.best_accuracy:
        user.best_accuracy = session_result["accuracy"]

    db.session.commit()

    return evaluate_achievements(user, session_result)


def _grant(user, code):
    achievement = Achievement.query.filter_by(code=code).first()
    if not achievement:
        return None
    already = UserAchievement.query.filter_by(user_id=user.id, achievement_id=achievement.id).first()
    if already:
        return None
    ua = UserAchievement(user_id=user.id, achievement_id=achievement.id)
    db.session.add(ua)
    user.xp += achievement.xp_reward
    return achievement


def evaluate_achievements(user, session_result):
    """Check achievement conditions after a session and grant any newly unlocked ones."""
    newly_earned = []

    session_count = user.sessions.count()
    total_commands = user.total_commands_typed()
    mode = session_result.get("mode", "")

    checks = []
    if session_count >= 1:
        checks.append("first_win")
    if session_result["accuracy"] >= 100:
        checks.append("perfect_accuracy")
    if session_result["wpm"] >= 100:
        checks.append("speed_100")
    if total_commands >= 500:
        checks.append("commands_500")
    if total_commands >= 1000:
        checks.append("commands_1000")
    if mode == "networking" and user.sessions.filter_by(mode="networking").count() >= 20:
        checks.append("networking_expert")
    if mode == "windows_server" and user.sessions.filter_by(mode="windows_server").count() >= 20:
        checks.append("server_expert")
    if user.level >= 50:
        checks.append("cmd_master")

    for code in checks:
        achievement = _grant(user, code)
        if achievement:
            newly_earned.append(achievement)

    if newly_earned:
        user.level = level_from_total_xp(user.xp)
        db.session.commit()

    return newly_earned


def get_leaderboard(order_by="xp", limit=50):
    """Return top users ordered by xp, best_wpm or best_accuracy."""
    from app.models import User
    column_map = {
        "xp": User.xp,
        "wpm": User.best_wpm,
        "accuracy": User.best_accuracy,
    }
    column = column_map.get(order_by, User.xp)
    return User.query.order_by(column.desc()).limit(limit).all()
