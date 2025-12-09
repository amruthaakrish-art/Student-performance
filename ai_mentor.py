import os
import json
from openai import OpenAI

# the newest OpenAI model is "gpt-5" which was released August 7, 2025
# do not change this unless explicitly requested by the user
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")

client = None
if OPENAI_API_KEY:
    client = OpenAI(api_key=OPENAI_API_KEY)


def get_ai_suggestions(user_data):
    if not client:
        return get_fallback_suggestions(user_data)
    
    try:
        prompt = f"""You are an encouraging AI study mentor for a student. Based on this student's data, provide personalized study suggestions.

Student Profile:
- CGPA: {user_data.get('cgpa', 0)}/4.0
- Attendance: {user_data.get('attendance', 0)}%
- Weekly Study Hours: {user_data.get('study_hours', 0)}
- Interests: {user_data.get('interests', 'Not specified')}
- Goals: {user_data.get('goals', 'Not specified')}
- Weak Subjects: {user_data.get('weak_subjects', 'Not specified')}

Provide a JSON response with these fields:
- "main_message": A short, motivational greeting (1-2 sentences)
- "suggestions": An array of 3 specific, actionable study tips
- "weakness_tip": One tip specifically for their weak subjects
- "predicted_improvement": A percentage (0-100) for potential improvement if they follow tips
- "mood_boost": An encouraging phrase to boost their mood

Be positive, specific, and encouraging!"""

        response = client.chat.completions.create(
            model="gpt-5",
            messages=[
                {"role": "system", "content": "You are a friendly, encouraging AI study mentor who helps students improve their academic performance. Always be positive and specific in your advice."},
                {"role": "user", "content": prompt}
            ],
            response_format={"type": "json_object"},
            max_completion_tokens=1024
        )
        
        result = json.loads(response.choices[0].message.content)
        return result
    except Exception as e:
        print(f"AI error: {e}")
        return get_fallback_suggestions(user_data)


def get_motivational_message(performance_score, streak):
    if not client:
        return get_fallback_motivation(performance_score, streak)
    
    try:
        prompt = f"""Generate a short, energetic motivational message for a student.
Their performance score is {performance_score}/100 and they have a {streak}-day streak.
Keep it under 20 words. Be encouraging and use gaming language like "level up", "power up", "quest", etc.
Respond with JSON: {{"message": "your message here"}}"""

        response = client.chat.completions.create(
            model="gpt-5",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"},
            max_completion_tokens=100
        )
        
        result = json.loads(response.choices[0].message.content)
        return result.get("message", "Keep pushing forward, champion!")
    except Exception as e:
        print(f"AI motivation error: {e}")
        return get_fallback_motivation(performance_score, streak)


def get_study_resources(weak_subjects):
    if not client:
        return get_fallback_resources(weak_subjects)
    
    try:
        prompt = f"""The student struggles with: {weak_subjects}
Suggest 3 free online resources to help them improve.
Respond with JSON: {{"resources": [{{"name": "Resource Name", "description": "Brief description", "type": "video/article/practice"}}]}}"""

        response = client.chat.completions.create(
            model="gpt-5",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"},
            max_completion_tokens=500
        )
        
        result = json.loads(response.choices[0].message.content)
        return result.get("resources", [])
    except Exception as e:
        print(f"AI resources error: {e}")
        return get_fallback_resources(weak_subjects)


def get_fallback_suggestions(user_data):
    cgpa = user_data.get('cgpa', 0)
    attendance = user_data.get('attendance', 0)
    study_hours = user_data.get('study_hours', 0)
    
    suggestions = []
    
    if cgpa < 3.0:
        suggestions.append("Focus on understanding core concepts before moving to advanced topics")
    if attendance < 80:
        suggestions.append("Try to improve your class attendance - every lecture counts!")
    if study_hours < 15:
        suggestions.append("Gradually increase your study time by 30 minutes each week")
    
    if len(suggestions) < 3:
        suggestions.extend([
            "Use the Pomodoro technique: 25 min study, 5 min break",
            "Create flashcards for quick revision",
            "Join a study group for collaborative learning"
        ])
    
    return {
        "main_message": "Hey there, scholar! Ready to level up your learning game?",
        "suggestions": suggestions[:3],
        "weakness_tip": "Practice problems daily in your weak subjects for 20 minutes",
        "predicted_improvement": min(30, max(10, int((100 - cgpa * 25) / 3))),
        "mood_boost": "Every expert was once a beginner. Keep going!"
    }


def get_fallback_motivation(performance_score, streak):
    messages = [
        "You're on fire! Keep that streak going!",
        "Level up in progress - don't stop now!",
        "Quest accepted! Time to conquer your goals!",
        "Your dedication is your superpower!",
        "Champions are made in moments like these!"
    ]
    import random
    return random.choice(messages)


def get_fallback_resources(weak_subjects):
    return [
        {"name": "Khan Academy", "description": "Free courses with practice exercises", "type": "video"},
        {"name": "Coursera", "description": "University-level courses for deep learning", "type": "video"},
        {"name": "Quizlet", "description": "Flashcards and practice tests", "type": "practice"}
    ]
