from django.shortcuts import render, redirect
from django.views.decorators.http import require_http_methods
from .models import TestResult

# MBTI Questions - Each question contributes to one dimension
QUESTIONS = [
    # E vs I (Extroversion vs Introversion)
    {
        'id': 1,
        'text': 'At a party, you tend to:',
        'dimension': 'E_I',
        'options': [
            {'text': 'Interact with many people, including strangers', 'value': 1},
            {'text': 'Interact with a few people you know well', 'value': -1},
        ]
    },
    {
        'id': 2,
        'text': 'After a long day, you prefer to:',
        'dimension': 'E_I',
        'options': [
            {'text': 'Go out and be around others', 'value': 1},
            {'text': 'Relax alone or with one close friend', 'value': -1},
        ]
    },
    {
        'id': 3,
        'text': 'You feel more energized when:',
        'dimension': 'E_I',
        'options': [
            {'text': 'Being in a group setting', 'value': 1},
            {'text': 'Having time to yourself', 'value': -1},
        ]
    },
    
    # S vs N (Sensing vs Intuition)
    {
        'id': 4,
        'text': 'When learning something new, you prefer to:',
        'dimension': 'S_N',
        'options': [
            {'text': 'Focus on facts and practical details', 'value': 1},
            {'text': 'Explore theories and possibilities', 'value': -1},
        ]
    },
    {
        'id': 5,
        'text': 'You tend to trust:',
        'dimension': 'S_N',
        'options': [
            {'text': 'Experience and what has worked before', 'value': 1},
            {'text': 'Your intuition and hunches', 'value': -1},
        ]
    },
    {
        'id': 6,
        'text': 'You are more interested in:',
        'dimension': 'S_N',
        'options': [
            {'text': 'What is real and present', 'value': 1},
            {'text': 'What could be and future possibilities', 'value': -1},
        ]
    },
    
    # T vs F (Thinking vs Feeling)
    {
        'id': 7,
        'text': 'When making decisions, you prioritize:',
        'dimension': 'T_F',
        'options': [
            {'text': 'Logic and objective analysis', 'value': 1},
            {'text': 'People\'s feelings and values', 'value': -1},
        ]
    },
    {
        'id': 8,
        'text': 'In arguments, you tend to:',
        'dimension': 'T_F',
        'options': [
            {'text': 'Stay detached and focus on facts', 'value': 1},
            {'text': 'Consider how people will be affected', 'value': -1},
        ]
    },
    {
        'id': 9,
        'text': 'You would rather be seen as:',
        'dimension': 'T_F',
        'options': [
            {'text': 'Fair and just', 'value': 1},
            {'text': 'Compassionate and empathetic', 'value': -1},
        ]
    },
    
    # J vs P (Judging vs Perceiving)
    {
        'id': 10,
        'text': 'You prefer to:',
        'dimension': 'J_P',
        'options': [
            {'text': 'Make plans and stick to them', 'value': 1},
            {'text': 'Stay flexible and adapt as you go', 'value': -1},
        ]
    },
    {
        'id': 11,
        'text': 'Your workspace is usually:',
        'dimension': 'J_P',
        'options': [
            {'text': 'Organized and structured', 'value': 1},
            {'text': 'Casual with organized chaos', 'value': -1},
        ]
    },
    {
        'id': 12,
        'text': 'You work better when:',
        'dimension': 'J_P',
        'options': [
            {'text': 'Following a schedule', 'value': 1},
            {'text': 'Going with the flow', 'value': -1},
        ]
    },
]

# MBTI Type Descriptions
MBTI_DESCRIPTIONS = {
    'INTJ': {
        'name': 'The Architect',
        'description': 'Imaginative and strategic thinkers, with a plan for everything.',
        'strengths': 'Independent, strategic, determined, and innovative',
        'careers': 'Scientist, Engineer, Professor, Strategist'
    },
    'INTP': {
        'name': 'The Logician',
        'description': 'Innovative inventors with an unquenchable thirst for knowledge.',
        'strengths': 'Analytical, creative, objective, and curious',
        'careers': 'Programmer, Philosopher, Researcher, Analyst'
    },
    'ENTJ': {
        'name': 'The Commander',
        'description': 'Bold, imaginative and strong-willed leaders.',
        'strengths': 'Strategic, confident, decisive, and ambitious',
        'careers': 'Executive, Entrepreneur, Lawyer, Manager'
    },
    'ENTP': {
        'name': 'The Debater',
        'description': 'Smart and curious thinkers who cannot resist an intellectual challenge.',
        'strengths': 'Quick-witted, innovative, resourceful, and charming',
        'careers': 'Entrepreneur, Inventor, Consultant, Debater'
    },
    'INFJ': {
        'name': 'The Advocate',
        'description': 'Quiet and mystical, yet very inspiring and tireless idealists.',
        'strengths': 'Insightful, principled, compassionate, and creative',
        'careers': 'Counselor, Writer, Psychologist, Teacher'
    },
    'INFP': {
        'name': 'The Mediator',
        'description': 'Poetic, kind and altruistic people, always eager to help.',
        'strengths': 'Idealistic, empathetic, creative, and open-minded',
        'careers': 'Writer, Artist, Counselor, Social Worker'
    },
    'ENFJ': {
        'name': 'The Protagonist',
        'description': 'Charismatic and inspiring leaders, able to mesmerize their listeners.',
        'strengths': 'Charismatic, inspiring, natural leaders, and altruistic',
        'careers': 'Teacher, Coach, Politician, HR Manager'
    },
    'ENFP': {
        'name': 'The Campaigner',
        'description': 'Enthusiastic, creative and sociable free spirits.',
        'strengths': 'Enthusiastic, creative, people-oriented, and optimistic',
        'careers': 'Actor, Teacher, Journalist, Consultant'
    },
    'ISTJ': {
        'name': 'The Logistician',
        'description': 'Practical and fact-minded individuals, whose reliability cannot be doubted.',
        'strengths': 'Responsible, organized, practical, and thorough',
        'careers': 'Accountant, Administrator, Military Officer, Inspector'
    },
    'ISFJ': {
        'name': 'The Defender',
        'description': 'Very dedicated and warm protectors, always ready to defend their loved ones.',
        'strengths': 'Supportive, reliable, patient, and observant',
        'careers': 'Nurse, Teacher, Administrator, Social Worker'
    },
    'ESTJ': {
        'name': 'The Executive',
        'description': 'Excellent administrators, unsurpassed at managing things or people.',
        'strengths': 'Organized, dedicated, practical, and direct',
        'careers': 'Manager, Judge, Officer, Business Administrator'
    },
    'ESFJ': {
        'name': 'The Consul',
        'description': 'Extraordinarily caring, social and popular people, always eager to help.',
        'strengths': 'Caring, social, loyal, and organized',
        'careers': 'Event Coordinator, HR Professional, Nurse, Teacher'
    },
    'ISTP': {
        'name': 'The Virtuoso',
        'description': 'Bold and practical experimenters, masters of all kinds of tools.',
        'strengths': 'Practical, hands-on, adaptable, and rational',
        'careers': 'Mechanic, Engineer, Pilot, Forensic Scientist'
    },
    'ISFP': {
        'name': 'The Adventurer',
        'description': 'Flexible and charming artists, always ready to explore and experience something new.',
        'strengths': 'Artistic, curious, flexible, and spontaneous',
        'careers': 'Artist, Designer, Musician, Veterinarian'
    },
    'ESTP': {
        'name': 'The Entrepreneur',
        'description': 'Smart, energetic and very perceptive people, who truly enjoy living on the edge.',
        'strengths': 'Energetic, perceptive, bold, and practical',
        'careers': 'Sales Representative, Paramedic, Entrepreneur, Detective'
    },
    'ESFP': {
        'name': 'The Entertainer',
        'description': 'Spontaneous, energetic and enthusiastic people – life is never boring around them.',
        'strengths': 'Spontaneous, enthusiastic, friendly, and fun-loving',
        'careers': 'Performer, Event Planner, Tour Guide, Social Worker'
    },
}


def home(request):
    """Display the home page"""
    return render(request, 'mbti_app/home.html')


def quiz(request):
    """Display the MBTI quiz"""
    return render(request, 'mbti_app/quiz.html', {'questions': QUESTIONS})


@require_http_methods(["POST"])
def calculate_result(request):
    """Calculate MBTI type from quiz responses"""
    # Initialize scores for each dimension
    e_i_score = 0  # Positive = E, Negative = I
    s_n_score = 0  # Positive = S, Negative = N
    t_f_score = 0  # Positive = T, Negative = F
    j_p_score = 0  # Positive = J, Negative = P
    
    # Process each answer
    for question in QUESTIONS:
        answer_key = f"q{question['id']}"
        answer_value = request.POST.get(answer_key)
        
        if answer_value:
            value = int(answer_value)
            dimension = question['dimension']
            
            if dimension == 'E_I':
                e_i_score += value
            elif dimension == 'S_N':
                s_n_score += value
            elif dimension == 'T_F':
                t_f_score += value
            elif dimension == 'J_P':
                j_p_score += value
    
    # Determine MBTI type
    mbti_type = ''
    mbti_type += 'E' if e_i_score > 0 else 'I'
    mbti_type += 'S' if s_n_score > 0 else 'N'
    mbti_type += 'T' if t_f_score > 0 else 'F'
    mbti_type += 'J' if j_p_score > 0 else 'P'
    
    # Save result to database
    name = request.POST.get('name', '')
    result = TestResult.objects.create(
        mbti_type=mbti_type,
        name=name,
        e_i_score=e_i_score,
        s_n_score=s_n_score,
        t_f_score=t_f_score,
        j_p_score=j_p_score
    )
    
    # Redirect to result page
    return redirect('result', result_id=result.id)


def result(request, result_id):
    """Display the MBTI result"""
    test_result = TestResult.objects.get(id=result_id)
    mbti_info = MBTI_DESCRIPTIONS.get(test_result.mbti_type, {})
    
    # Calculate percentages for visual display
    total_e_i = abs(test_result.e_i_score)
    total_s_n = abs(test_result.s_n_score)
    total_t_f = abs(test_result.t_f_score)
    total_j_p = abs(test_result.j_p_score)
    
    max_score = len([q for q in QUESTIONS if q['dimension'] == 'E_I'])
    
    context = {
        'result': test_result,
        'mbti_info': mbti_info,
        'e_i_percent': int((total_e_i / max_score) * 100) if max_score > 0 else 50,
        's_n_percent': int((total_s_n / max_score) * 100) if max_score > 0 else 50,
        't_f_percent': int((total_t_f / max_score) * 100) if max_score > 0 else 50,
        'j_p_percent': int((total_j_p / max_score) * 100) if max_score > 0 else 50,
    }
    
    return render(request, 'mbti_app/result.html', context)


def stats(request):
    """Display statistics of all tests taken"""
    results = TestResult.objects.all()
    
    # Count each MBTI type
    type_counts = {}
    for result in results:
        type_counts[result.mbti_type] = type_counts.get(result.mbti_type, 0) + 1
    
    context = {
        'total_tests': results.count(),
        'type_counts': type_counts,
        'recent_results': results[:10]
    }
    
    return render(request, 'mbti_app/stats.html', context)
