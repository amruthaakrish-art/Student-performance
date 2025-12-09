from datetime import datetime, date
from app import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash


class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256))
    
    cgpa = db.Column(db.Float, default=0.0)
    attendance = db.Column(db.Float, default=0.0)
    study_hours = db.Column(db.Float, default=0.0)
    interests = db.Column(db.Text, default="")
    goals = db.Column(db.Text, default="")
    weak_subjects = db.Column(db.Text, default="")
    
    xp = db.Column(db.Integer, default=0)
    level = db.Column(db.Integer, default=1)
    streak = db.Column(db.Integer, default=0)
    last_login_date = db.Column(db.Date, default=date.today)
    
    profile_completed = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    achievements = db.relationship('UserAchievement', backref='user', lazy=True)
    quest_progress = db.relationship('UserQuest', backref='user', lazy=True)
    weekly_data = db.relationship('WeeklyData', backref='user', lazy=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def get_level_title(self):
        titles = {
            1: "Beginner",
            2: "Apprentice",
            3: "Scholar",
            4: "Rising Star",
            5: "Study Warrior",
            6: "Knowledge Seeker",
            7: "Academic Hero",
            8: "Top Performer",
            9: "Elite Scholar",
            10: "Legendary Mind"
        }
        return titles.get(min(self.level, 10), "Master")
    
    def xp_for_next_level(self):
        return self.level * 500
    
    def xp_progress_percent(self):
        current_level_xp = (self.level - 1) * 500
        next_level_xp = self.level * 500
        progress = self.xp - current_level_xp
        return min(100, int((progress / next_level_xp) * 100))
    
    def add_xp(self, amount):
        self.xp += amount
        while self.xp >= self.level * 500:
            self.level += 1
        return self.level
    
    def get_mood(self):
        score = (self.cgpa * 10) + (self.attendance * 0.5) + (self.study_hours * 2)
        if score >= 80:
            return "excellent"
        elif score >= 60:
            return "good"
        elif score >= 40:
            return "okay"
        else:
            return "needs_work"
    
    def get_performance_score(self):
        score = (self.cgpa * 25) + (self.attendance * 0.4) + (self.study_hours * 3)
        return min(100, max(0, int(score)))


class Achievement(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    icon = db.Column(db.String(50), default="award")
    xp_reward = db.Column(db.Integer, default=100)
    requirement_type = db.Column(db.String(50))
    requirement_value = db.Column(db.Float)
    
    user_achievements = db.relationship('UserAchievement', backref='achievement', lazy=True)


class UserAchievement(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    achievement_id = db.Column(db.Integer, db.ForeignKey('achievement.id'), nullable=False)
    unlocked_at = db.Column(db.DateTime, default=datetime.utcnow)


class Quest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    xp_reward = db.Column(db.Integer, default=50)
    quest_type = db.Column(db.String(50))
    icon = db.Column(db.String(50), default="target")
    is_daily = db.Column(db.Boolean, default=True)
    
    user_quests = db.relationship('UserQuest', backref='quest', lazy=True)


class UserQuest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    quest_id = db.Column(db.Integer, db.ForeignKey('quest.id'), nullable=False)
    completed = db.Column(db.Boolean, default=False)
    completed_at = db.Column(db.DateTime)
    assigned_date = db.Column(db.Date, default=date.today)


class WeeklyData(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    date = db.Column(db.Date, nullable=False)
    study_hours = db.Column(db.Float, default=0)
    attendance = db.Column(db.Float, default=0)
    xp_earned = db.Column(db.Integer, default=0)
