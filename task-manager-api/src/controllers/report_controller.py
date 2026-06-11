from flask import jsonify, request
from src.config.database import db
from src.models.task import Task
from src.models.user import User
from src.models.category import Category
from datetime import datetime, timedelta

def summary_report():
    total_tasks = Task.query.count()
    total_users = User.query.count()
    total_categories = Category.query.count()

    tasks_by_status = {
        'pending': Task.query.filter_by(status='pending').count(),
        'in_progress': Task.query.filter_by(status='in_progress').count(),
        'done': Task.query.filter_by(status='done').count(),
        'cancelled': Task.query.filter_by(status='cancelled').count(),
    }

    tasks_by_priority = {
        'critical': Task.query.filter_by(priority=1).count(),
        'high': Task.query.filter_by(priority=2).count(),
        'medium': Task.query.filter_by(priority=3).count(),
        'low': Task.query.filter_by(priority=4).count(),
        'minimal': Task.query.filter_by(priority=5).count(),
    }

    overdue_tasks = []
    for t in Task.query.all():
        if t.is_overdue:
            overdue_tasks.append({
                'id': t.id,
                'title': t.title,
                'due_date': t.due_date.isoformat(),
                'days_overdue': (datetime.utcnow() - t.due_date).days
            })

    seven_days_ago = datetime.utcnow() - timedelta(days=7)
    recent_activity = {
        'tasks_created_last_7_days': Task.query.filter(Task.created_at >= seven_days_ago).count(),
        'tasks_completed_last_7_days': Task.query.filter(Task.status == 'done', Task.updated_at >= seven_days_ago).count(),
    }

    user_stats = []
    for u in User.query.all():
        total = len(u.tasks)
        completed = sum(1 for t in u.tasks if t.status == 'done')
        user_stats.append({
            'user_id': u.id,
            'user_name': u.name,
            'total_tasks': total,
            'completed_tasks': completed,
            'completion_rate': round((completed / total) * 100, 2) if total > 0 else 0
        })

    report = {
        'generated_at': datetime.utcnow().isoformat(),
        'overview': {
            'total_tasks': total_tasks,
            'total_users': total_users,
            'total_categories': total_categories,
        },
        'tasks_by_status': tasks_by_status,
        'tasks_by_priority': tasks_by_priority,
        'overdue': {
            'count': len(overdue_tasks),
            'tasks': overdue_tasks,
        },
        'recent_activity': recent_activity,
        'user_productivity': user_stats,
    }

    return jsonify(report), 200

def user_report(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'Usuário não encontrado'}), 404

    tasks = user.tasks
    total = len(tasks)
    stats = {
        'total_tasks': total,
        'done': sum(1 for t in tasks if t.status == 'done'),
        'pending': sum(1 for t in tasks if t.status == 'pending'),
        'in_progress': sum(1 for t in tasks if t.status == 'in_progress'),
        'cancelled': sum(1 for t in tasks if t.status == 'cancelled'),
        'overdue': sum(1 for t in tasks if t.is_overdue),
        'high_priority': sum(1 for t in tasks if t.priority <= 2),
    }
    stats['completion_rate'] = round((stats['done'] / total) * 100, 2) if total > 0 else 0

    return jsonify({
        'user': {'id': user.id, 'name': user.name, 'email': user.email},
        'statistics': stats
    }), 200
