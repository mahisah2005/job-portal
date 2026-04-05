from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Question, QuizResult
import random

@login_required
def start_quiz(request):
    history = QuizResult.objects.filter(user=request.user).order_by('-date')
    return render(request, 'quiz/start.html', {'history': history})

@login_required
def play_quiz(request):
    if request.method == 'POST':
        score = 0
        q_ids = request.POST.get('q_ids', '').split(',')
        total_questions = len([q for q in q_ids if q])
        
        for key, value in request.POST.items():
            if key.startswith('question_'):
                q_id = int(key.replace('question_', ''))
                try:
                    question = Question.objects.get(id=q_id)
                    # Options are passed identically matching exactly to database values structure
                    if question.correct_answer == value:
                        score += 1
                except Question.DoesNotExist:
                    pass
        
        if total_questions > 0:
            QuizResult.objects.create(user=request.user, score=score, total_questions=total_questions)
            from notifications.models import Notification
            Notification.objects.create(
                user=request.user,
                message=f"You successfully completed a Skill Assessment test. You scored {score} out of {total_questions}!",
                notification_type='Result'
            )
            
        request.session['last_score'] = score
        request.session['last_total'] = total_questions
        return redirect('quiz_result')

    # Load questions (take up to 5 at random)
    all_questions = list(Question.objects.all())
    if len(all_questions) >= 5:
        selected_questions = random.sample(all_questions, 5)
    else:
        selected_questions = all_questions
        
    q_ids = ",".join([str(q.id) for q in selected_questions])
    return render(request, 'quiz/play.html', {'questions': selected_questions, 'q_ids': q_ids})

@login_required
def result_quiz(request):
    score = request.session.get('last_score', 0)
    total = request.session.get('last_total', 0)
    return render(request, 'quiz/result.html', {'score': score, 'total': total})
