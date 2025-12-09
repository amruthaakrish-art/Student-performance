from datetime import datetime, date, timedelta
from flask import render_template, redirect, url_for, flash, request, session
from flask_login import login_user, logout_user, login_required, current_user
from app import app, db, login_manager
from models import User, Achievement, UserAchievement, Quest, UserQuest, WeeklyData
from ai_mentor import get_ai_suggestions, get_motivational_message, get_study_resources
import random


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


def init_achievements():
    if Achievement.query.count() == 0:
        achievements = [
            Achievement(name="First Steps", description="Complete your profile setup", icon="user-check", xp_reward=100, requirement_type="profile", requirement_value=1),
            Achievement(name="Study Warrior", description="Study for 20+ hours in a week", icon="sword", xp_reward=200, requirement_type="study_hours", requirement_value=20),
            Achievement(name="Perfect Attendance", description="Reach 95% attendance", icon="calendar-check", xp_reward=250, requirement_type="attendance", requirement_value=95),
            Achievement(name="Rising Star", description="Reach Level 5", icon="star", xp_reward=300, requirement_type="level", requirement_value=5),
            Achievement(name="Top Performer", description="Get CGPA above 3.5", icon="trophy", xp_reward=400, requirement_type="cgpa", requirement_value=3.5),
            Achievement(name="Quest Master", description="Complete 10 quests", icon="target", xp_reward=200, requirement_type="quests", requirement_value=10),
            Achievement(name="Streak Champion", description="Maintain a 7-day streak", icon="flame", xp_reward=300, requirement_type="streak", requirement_value=7),
            Achievement(name="Knowledge Seeker", description="Reach Level 10", icon="book-open", xp_reward=500, requirement_type="level", requirement_value=10),
            Achievement(name="Consistency King", description="Complete 30 quests", icon="crown", xp_reward=400, requirement_type="quests", requirement_value=30),
            Achievement(name="Academic Hero", description="Score 90%+ performance", icon="shield", xp_reward=500, requirement_type="performance", requirement_value=90),
        ]
        db.session.add_all(achievements)
        db.session.commit()


def init_quests():
    if Quest.query.count() == 0:
        quests = [
            Quest(title="Study for 30 minutes", description="Dedicate 30 focused minutes to studying", xp_reward=50, quest_type="study", icon="clock"),
            Quest(title="Review your notes", description="Go through today's class notes", xp_reward=30, quest_type="review", icon="file-text"),
            Quest(title="Attend all classes", description="Don't miss any class today", xp_reward=75, quest_type="attendance", icon="calendar"),
            Quest(title="Practice problems", description="Solve at least 5 practice problems", xp_reward=60, quest_type="practice", icon="edit-3"),
            Quest(title="Read a chapter", description="Complete reading one full chapter", xp_reward=80, quest_type="reading", icon="book"),
            Quest(title="Help a classmate", description="Explain a concept to a fellow student", xp_reward=40, quest_type="social", icon="users"),
            Quest(title="Take a mock test", description="Attempt a practice quiz or test", xp_reward=100, quest_type="test", icon="clipboard"),
            Quest(title="Organize study materials", description="Sort and organize your notes/books", xp_reward=35, quest_type="organize", icon="folder"),
        ]
        db.session.add_all(quests)
        db.session.commit()


def assign_daily_quests(user):
    today = date.today()
    existing = UserQuest.query.filter_by(user_id=user.id, assigned_date=today).first()
    
    if not existing:
        all_quests = Quest.query.filter_by(is_daily=True).all()
        selected = random.sample(all_quests, min(4, len(all_quests)))
        
        for quest in selected:
            user_quest = UserQuest(user_id=user.id, quest_id=quest.id, assigned_date=today)
            db.session.add(user_quest)
        db.session.commit()


def check_achievements(user):
    all_achievements = Achievement.query.all()
    unlocked = [ua.achievement_id for ua in user.achievements]
    new_unlocks = []
    
    completed_quests = UserQuest.query.filter_by(user_id=user.id, completed=True).count()
    performance = user.get_performance_score()
    
    for achievement in all_achievements:
        if achievement.id in unlocked:
            continue
            
        earned = False
        if achievement.requirement_type == "profile" and user.profile_completed:
            earned = True
        elif achievement.requirement_type == "study_hours" and user.study_hours >= achievement.requirement_value:
            earned = True
        elif achievement.requirement_type == "attendance" and user.attendance >= achievement.requirement_value:
            earned = True
        elif achievement.requirement_type == "level" and user.level >= achievement.requirement_value:
            earned = True
        elif achievement.requirement_type == "cgpa" and user.cgpa >= achievement.requirement_value:
            earned = True
        elif achievement.requirement_type == "quests" and completed_quests >= achievement.requirement_value:
            earned = True
        elif achievement.requirement_type == "streak" and user.streak >= achievement.requirement_value:
            earned = True
        elif achievement.requirement_type == "performance" and performance >= achievement.requirement_value:
            earned = True
        
        if earned:
            user_achievement = UserAchievement(user_id=user.id, achievement_id=achievement.id)
            db.session.add(user_achievement)
            user.add_xp(achievement.xp_reward)
            new_unlocks.append(achievement)
    
    if new_unlocks:
        db.session.commit()
    
    return new_unlocks


def update_streak(user):
    today = date.today()
    if user.last_login_date:
        days_diff = (today - user.last_login_date).days
        if days_diff == 1:
            user.streak += 1
        elif days_diff > 1:
            user.streak = 1
    else:
        user.streak = 1
    
    user.last_login_date = today
    db.session.commit()


@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return render_template('index.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        
        if not username or not email or not password:
            flash('All fields are required', 'error')
            return render_template('register.html')
        
        if User.query.filter_by(username=username).first():
            flash('Username already taken', 'error')
            return render_template('register.html')
        
        if User.query.filter_by(email=email).first():
            flash('Email already registered', 'error')
            return render_template('register.html')
        
        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        
        login_user(user)
        flash('Welcome aboard! Let\'s set up your profile.', 'success')
        return redirect(url_for('profile_setup'))
    
    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            login_user(user)
            update_streak(user)
            
            if not user.profile_completed:
                return redirect(url_for('profile_setup'))
            
            return redirect(url_for('dashboard'))
        
        flash('Invalid username or password', 'error')
    
    return render_template('login.html')


@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Logged out successfully. See you soon!', 'info')
    return redirect(url_for('index'))


@app.route('/profile-setup', methods=['GET', 'POST'])
@login_required
def profile_setup():
    if request.method == 'POST':
        current_user.cgpa = float(request.form.get('cgpa', 0))
        current_user.attendance = float(request.form.get('attendance', 0))
        current_user.study_hours = float(request.form.get('study_hours', 0))
        current_user.interests = request.form.get('interests', '')
        current_user.goals = request.form.get('goals', '')
        current_user.weak_subjects = request.form.get('weak_subjects', '')
        current_user.profile_completed = True
        
        current_user.add_xp(100)
        db.session.commit()
        
        check_achievements(current_user)
        
        flash('Profile updated! You earned 100 XP!', 'success')
        return redirect(url_for('dashboard'))
    
    return render_template('profile_setup.html')


@app.route('/dashboard')
@login_required
def dashboard():
    if not current_user.profile_completed:
        return redirect(url_for('profile_setup'))
    
    init_achievements()
    init_quests()
    assign_daily_quests(current_user)
    new_achievements = check_achievements(current_user)
    
    today = date.today()
    daily_quests = UserQuest.query.filter_by(
        user_id=current_user.id, 
        assigned_date=today
    ).all()
    
    unlocked_achievements = UserAchievement.query.filter_by(user_id=current_user.id).all()
    all_achievements = Achievement.query.all()
    
    weekly_data = []
    for i in range(7):
        day = today - timedelta(days=6-i)
        data = WeeklyData.query.filter_by(user_id=current_user.id, date=day).first()
        weekly_data.append({
            'date': day.strftime('%a'),
            'study_hours': data.study_hours if data else 0,
            'xp': data.xp_earned if data else 0
        })
    
    user_data = {
        'cgpa': current_user.cgpa,
        'attendance': current_user.attendance,
        'study_hours': current_user.study_hours,
        'interests': current_user.interests,
        'goals': current_user.goals,
        'weak_subjects': current_user.weak_subjects
    }
    
    ai_suggestions = get_ai_suggestions(user_data)
    motivation = get_motivational_message(current_user.get_performance_score(), current_user.streak)
    
    return render_template('dashboard.html',
        daily_quests=daily_quests,
        unlocked_achievements=unlocked_achievements,
        all_achievements=all_achievements,
        weekly_data=weekly_data,
        ai_suggestions=ai_suggestions,
        motivation=motivation,
        new_achievements=new_achievements,
        mood=current_user.get_mood(),
        performance_score=current_user.get_performance_score()
    )


@app.route('/complete-quest/<int:quest_id>', methods=['POST'])
@login_required
def complete_quest(quest_id):
    user_quest = UserQuest.query.filter_by(
        user_id=current_user.id,
        quest_id=quest_id,
        completed=False
    ).first()
    
    if user_quest:
        user_quest.completed = True
        user_quest.completed_at = datetime.utcnow()
        
        quest = Quest.query.get(quest_id)
        current_user.add_xp(quest.xp_reward)
        
        today = date.today()
        weekly = WeeklyData.query.filter_by(user_id=current_user.id, date=today).first()
        if not weekly:
            weekly = WeeklyData(user_id=current_user.id, date=today)
            db.session.add(weekly)
        weekly.xp_earned += quest.xp_reward
        
        db.session.commit()
        
        check_achievements(current_user)
        
        return {'success': True, 'xp': quest.xp_reward, 'total_xp': current_user.xp, 'level': current_user.level}
    
    return {'success': False}


@app.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    if request.method == 'POST':
        current_user.cgpa = float(request.form.get('cgpa', current_user.cgpa))
        current_user.attendance = float(request.form.get('attendance', current_user.attendance))
        current_user.study_hours = float(request.form.get('study_hours', current_user.study_hours))
        current_user.interests = request.form.get('interests', current_user.interests)
        current_user.goals = request.form.get('goals', current_user.goals)
        current_user.weak_subjects = request.form.get('weak_subjects', current_user.weak_subjects)
        
        db.session.commit()
        flash('Profile updated successfully!', 'success')
        return redirect(url_for('profile'))
    
    return render_template('profile.html')


@app.route('/achievements')
@login_required
def achievements():
    all_achievements = Achievement.query.all()
    unlocked_ids = [ua.achievement_id for ua in current_user.achievements]
    
    return render_template('achievements.html',
        achievements=all_achievements,
        unlocked_ids=unlocked_ids
    )


@app.route('/quests')
@login_required
def quests():
    today = date.today()
    daily_quests = UserQuest.query.filter_by(
        user_id=current_user.id,
        assigned_date=today
    ).all()
    
    completed_count = UserQuest.query.filter_by(user_id=current_user.id, completed=True).count()
    
    return render_template('quests.html',
        daily_quests=daily_quests,
        completed_count=completed_count
    )


@app.route('/ai-assistant')
@login_required
def ai_assistant():
    user_data = {
        'cgpa': current_user.cgpa,
        'attendance': current_user.attendance,
        'study_hours': current_user.study_hours,
        'interests': current_user.interests,
        'goals': current_user.goals,
        'weak_subjects': current_user.weak_subjects
    }
    
    suggestions = get_ai_suggestions(user_data)
    resources = get_study_resources(current_user.weak_subjects)
    
    return render_template('ai_assistant.html',
        suggestions=suggestions,
        resources=resources
    )


@app.route('/leaderboard')
@login_required
def leaderboard():
    top_users = User.query.filter_by(profile_completed=True).order_by(User.xp.desc()).limit(20).all()
    
    user_rank = None
    for i, user in enumerate(top_users):
        if user.id == current_user.id:
            user_rank = i + 1
            break
    
    if user_rank is None:
        all_users_ranked = User.query.filter_by(profile_completed=True).order_by(User.xp.desc()).all()
        for i, user in enumerate(all_users_ranked):
            if user.id == current_user.id:
                user_rank = i + 1
                break
    
    return render_template('leaderboard.html',
        top_users=top_users,
        user_rank=user_rank
    )
