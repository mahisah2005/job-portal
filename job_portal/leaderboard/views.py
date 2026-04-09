from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.utils import timezone
from .models import LeaderboardEntry, StudentAchievement
from django.contrib.auth import get_user_model

User = get_user_model()


def update_leaderboard():
    """Recalculate and update all leaderboard rankings"""
    # Get or create entries for all users
    for user in User.objects.filter(is_active=True):
        entry, created = LeaderboardEntry.objects.get_or_create(user=user)
        entry.calculate_scores()
    
    # Update rankings based on total_score
    entries = LeaderboardEntry.objects.all().order_by('-total_score', 'created_at')
    for rank, entry in enumerate(entries, 1):
        entry.rank = rank
        entry.save(update_fields=['rank'])


@login_required
def leaderboard_view(request):
    """Display leaderboard with top 10 and current user's position"""
    
    # Update leaderboard
    update_leaderboard()
    
    # Get top 10
    top_10 = LeaderboardEntry.objects.all()[:10]
    
    # Get current user's entry
    user_entry = get_object_or_404(LeaderboardEntry, user=request.user)
    
    # Get surrounding users (3 above, 3 below current user)
    user_rank = user_entry.rank
    surrounding_entries = LeaderboardEntry.objects.filter(
        rank__range=(max(1, user_rank - 3), min(LeaderboardEntry.objects.count(), user_rank + 3))
    )
    
    # Get user's achievements
    achievements = StudentAchievement.objects.filter(user=request.user).order_by('-earned_at')
    
    # Calculate percentiles
    total_users = LeaderboardEntry.objects.count()
    user_percentile = ((total_users - user_rank) / total_users) * 100 if total_users > 0 else 0
    
    context = {
        'top_10': top_10,
        'user_entry': user_entry,
        'surrounding_entries': surrounding_entries,
        'achievements': achievements,
        'user_percentile': int(user_percentile),
        'total_users': total_users,
    }
    
    return render(request, 'leaderboard/leaderboard.html', context)


@login_required
def user_profile_ranking(request, username=None):
    """View specific user's ranking and achievements"""
    
    if username:
        user = get_object_or_404(User, username=username)
    else:
        user = request.user
    
    entry = get_object_or_404(LeaderboardEntry, user=user)
    achievements = StudentAchievement.objects.filter(user=user).order_by('-earned_at')
    
    # Get nearby ranks
    nearby_ranks = LeaderboardEntry.objects.filter(
        rank__range=(max(1, entry.rank - 2), min(LeaderboardEntry.objects.count(), entry.rank + 2))
    ).order_by('rank')
    
    context = {
        'profile_user': user,
        'entry': entry,
        'achievements': achievements,
        'nearby_ranks': nearby_ranks,
    }
    
    return render(request, 'leaderboard/user_ranking.html', context)


def leaderboard_api_data(request):
    """API endpoint for leaderboard data (for AJAX updates)"""
    from django.http import JsonResponse
    
    update_leaderboard()
    
    # Get top 10
    top_10_entries = LeaderboardEntry.objects.all()[:10]
    
    data = {
        'top_10': [
            {
                'rank': entry.rank,
                'username': entry.user.username,
                'name': f"{entry.user.first_name} {entry.user.last_name}".strip() or entry.user.username,
                'total_score': entry.total_score,
                'skills_score': entry.skills_score,
                'resume_score': entry.resume_score,
                'activity_score': entry.activity_score,
            }
            for entry in top_10_entries
        ]
    }
    
    return JsonResponse(data)

