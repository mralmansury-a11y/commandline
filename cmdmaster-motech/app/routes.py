"""
Main blueprint: page routes and the JSON API used by the typing engine.
"""
import random
from flask import Blueprint, render_template, jsonify, request
from flask_login import login_required, current_user

from app import db
from app.models import TypingSession, UserAchievement
from app.commands import get_commands_for_mode, MODE_CATEGORY_MAP, TOTAL_COMMAND_COUNT
from app.descriptions import get_description
from app.services import apply_session_rewards, get_leaderboard, xp_required_for_level
from app.utils import safe_int, safe_float, clamp

main_bp = Blueprint("main", __name__)

VALID_MODES = list(MODE_CATEGORY_MAP.keys())
VALID_TIMES = [15, 30, 60, 120, 300, 0]  # 0 = unlimited


@main_bp.route("/")
def index():
    return render_template(
        "index.html",
        modes=VALID_MODES,
        times=VALID_TIMES,
        total_commands=TOTAL_COMMAND_COUNT,
    )


@main_bp.route("/dashboard")
@login_required
def dashboard():
    recent_sessions = (
        current_user.sessions.order_by(TypingSession.date.desc()).limit(10).all()
    )
    earned = (
        UserAchievement.query.filter_by(user_id=current_user.id)
        .order_by(UserAchievement.earned_at.desc())
        .all()
    )
    next_level_xp = xp_required_for_level(current_user.level + 1)
    return render_template(
        "dashboard.html",
        recent_sessions=recent_sessions,
        earned_achievements=earned,
        next_level_xp=next_level_xp,
    )


@main_bp.route("/statistics")
@login_required
def statistics():
    all_sessions = current_user.sessions.order_by(TypingSession.date.asc()).all()
    return render_template("statistics.html", sessions=all_sessions)


@main_bp.route("/leaderboard")
def leaderboard():
    order_by = request.args.get("by", "xp")
    if order_by not in ("xp", "wpm", "accuracy"):
        order_by = "xp"
    top_users = get_leaderboard(order_by=order_by, limit=50)
    return render_template("leaderboard.html", top_users=top_users, order_by=order_by)


# ---------------------------------------------------------------------------
# JSON API
# ---------------------------------------------------------------------------

@main_bp.route("/api/commands")
def api_commands():
    """Return a shuffled batch of commands for the requested training mode."""
    mode = request.args.get("mode", "mixed")
    if mode not in VALID_MODES:
        mode = "mixed"
    count = clamp(safe_int(request.args.get("count", 60), 60), 10, 300)

    pool = get_commands_for_mode(mode)
    pool = list(pool)
    random.shuffle(pool)

    # Repeat the shuffled pool if the requested count exceeds the pool size,
    # so unlimited-time rounds never run out of commands.
    commands = []
    while len(commands) < count:
        random.shuffle(pool)
        commands.extend(pool)
    commands = commands[:count]
    payload = [{"command": c, "description": get_description(c)} for c in commands]

    return jsonify({"mode": mode, "commands": payload})


@main_bp.route("/api/session", methods=["POST"])
@login_required
def api_submit_session():
    """Persist a completed typing session and return updated stats + achievements."""
    data = request.get_json(silent=True) or {}

    mode = data.get("mode", "mixed")
    if mode not in VALID_MODES:
        mode = "mixed"

    time_limit = safe_int(data.get("time_limit"), 0)
    duration = safe_float(data.get("duration"), 0.0)
    score = safe_int(data.get("score"), 0)
    accuracy = clamp(safe_float(data.get("accuracy"), 0.0), 0.0, 100.0)
    wpm = max(0.0, safe_float(data.get("wpm"), 0.0))
    cpm = max(0.0, safe_float(data.get("cpm"), 0.0))
    mistakes = max(0, safe_int(data.get("mistakes"), 0))
    correct_commands = max(0, safe_int(data.get("correct_commands"), 0))
    wrong_commands = max(0, safe_int(data.get("wrong_commands"), 0))

    session = TypingSession(
        user_id=current_user.id,
        mode=mode,
        time_limit=time_limit,
        duration=duration,
        score=score,
        accuracy=accuracy,
        wpm=wpm,
        cpm=cpm,
        mistakes=mistakes,
        correct_commands=correct_commands,
        wrong_commands=wrong_commands,
    )
    db.session.add(session)
    db.session.commit()

    session_result = {
        "mode": mode,
        "score": score,
        "accuracy": accuracy,
        "wpm": wpm,
        "correct_commands": correct_commands,
    }
    new_achievements = apply_session_rewards(current_user, session_result)

    session.xp_earned = session_result["xp_earned"]
    db.session.commit()

    return jsonify({
        "session": session.to_dict(),
        "user": current_user.to_public_dict(),
        "new_achievements": [
            {"title": a.title, "description": a.description, "icon": a.icon, "xp_reward": a.xp_reward}
            for a in new_achievements
        ],
    })


@main_bp.route("/api/user/summary")
@login_required
def api_user_summary():
    return jsonify(current_user.to_public_dict())
