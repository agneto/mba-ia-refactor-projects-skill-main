from flask import jsonify, request
from src.config.database import db
from src.models.task import Task
from src.models.user import User
from src.models.category import Category
from datetime import datetime

def get_tasks():
    tasks = Task.query.all()
    result = []
    for t in tasks:
        task_data = t.to_dict()
        if t.user:
            task_data['user_name'] = t.user.name
        else:
            task_data['user_name'] = None
        
        if t.category:
            task_data['category_name'] = t.category.name
        else:
            task_data['category_name'] = None
            
        result.append(task_data)
    return jsonify(result), 200

def get_task(task_id):
    task = Task.query.get(task_id)
    if not task:
        return jsonify({'error': 'Task não encontrada'}), 404
    return jsonify(task.to_dict()), 200

def create_task():
    data = request.get_json()
    if not data or 'title' not in data:
        return jsonify({'error': 'Título é obrigatório'}), 400

    title = data.get('title')
    if len(title) < 3 or len(title) > 200:
        return jsonify({'error': 'Título deve ter entre 3 e 200 caracteres'}), 400

    due_date = None
    if data.get('due_date'):
        try:
            due_date = datetime.strptime(data['due_date'], '%Y-%m-%d')
        except ValueError:
            return jsonify({'error': 'Formato de data inválido. Use YYYY-MM-DD'}), 400

    tags = data.get('tags')
    if isinstance(tags, list):
        tags = ','.join(tags)

    task = Task(
        title=title,
        description=data.get('description', ''),
        status=data.get('status', 'pending'),
        priority=data.get('priority', 3),
        user_id=data.get('user_id'),
        category_id=data.get('category_id'),
        due_date=due_date,
        tags=tags
    )

    db.session.add(task)
    db.session.commit()
    return jsonify(task.to_dict()), 201

def update_task(task_id):
    task = Task.query.get(task_id)
    if not task:
        return jsonify({'error': 'Task não encontrada'}), 404

    data = request.get_json()
    if not data:
        return jsonify({'error': 'Dados inválidos'}), 400

    if 'title' in data:
        title = data['title']
        if len(title) < 3 or len(title) > 200:
            return jsonify({'error': 'Título inválido'}), 400
        task.title = title

    if 'description' in data:
        task.description = data['description']

    if 'status' in data:
        if data['status'] not in ['pending', 'in_progress', 'done', 'cancelled']:
            return jsonify({'error': 'Status inválido'}), 400
        task.status = data['status']

    if 'priority' in data:
        if not (1 <= data['priority'] <= 5):
            return jsonify({'error': 'Prioridade inválida'}), 400
        task.priority = data['priority']

    if 'due_date' in data:
        if data['due_date']:
            try:
                task.due_date = datetime.strptime(data['due_date'], '%Y-%m-%d')
            except ValueError:
                return jsonify({'error': 'Formato de data inválido'}), 400
        else:
            task.due_date = None

    if 'tags' in data:
        tags = data['tags']
        task.tags = ','.join(tags) if isinstance(tags, list) else tags

    task.user_id = data.get('user_id', task.user_id)
    task.category_id = data.get('category_id', task.category_id)

    db.session.commit()
    return jsonify(task.to_dict()), 200

def delete_task(task_id):
    task = Task.query.get(task_id)
    if not task:
        return jsonify({'error': 'Task não encontrada'}), 404
    
    db.session.delete(task)
    db.session.commit()
    return jsonify({'message': 'Task deletada com sucesso'}), 200

def search_tasks():
    query = request.args.get('q', '')
    status = request.args.get('status', '')
    priority = request.args.get('priority', '')
    user_id = request.args.get('user_id', '')

    tasks = Task.query

    if query:
        tasks = tasks.filter(db.or_(Task.title.contains(query), Task.description.contains(query)))
    if status:
        tasks = tasks.filter(Task.status == status)
    if priority:
        tasks = tasks.filter(Task.priority == int(priority))
    if user_id:
        tasks = tasks.filter(Task.user_id == int(user_id))

    return jsonify([t.to_dict() for t in tasks.all()]), 200

def task_stats():
    total = Task.query.count()
    if total == 0:
        return jsonify({
            'total': 0, 'pending': 0, 'in_progress': 0, 'done': 0, 
            'cancelled': 0, 'overdue': 0, 'completion_rate': 0
        }), 200

    stats = {
        'total': total,
        'pending': Task.query.filter_by(status='pending').count(),
        'in_progress': Task.query.filter_by(status='in_progress').count(),
        'done': Task.query.filter_by(status='done').count(),
        'cancelled': Task.query.filter_by(status='cancelled').count(),
    }
    
    overdue_count = sum(1 for t in Task.query.all() if t.is_overdue)
    stats['overdue'] = overdue_count
    stats['completion_rate'] = round((stats['done'] / total) * 100, 2)
    
    return jsonify(stats), 200
