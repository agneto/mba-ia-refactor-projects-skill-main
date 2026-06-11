from flask import jsonify, request
from src.config.database import db
from src.models.category import Category
from src.models.task import Task

def get_categories():
    categories = Category.query.all()
    result = []
    for c in categories:
        cat_data = c.to_dict()
        cat_data['task_count'] = Task.query.filter_by(category_id=c.id).count()
        result.append(cat_data)
    return jsonify(result), 200

def create_category():
    data = request.get_json()
    if not data or 'name' not in data:
        return jsonify({'error': 'Nome é obrigatório'}), 400

    category = Category(
        name=data['name'],
        description=data.get('description', ''),
        color=data.get('color', '#000000')
    )

    db.session.add(category)
    db.session.commit()
    return jsonify(category.to_dict()), 201

def update_category(cat_id):
    cat = Category.query.get(cat_id)
    if not cat:
        return jsonify({'error': 'Categoria não encontrada'}), 404

    data = request.get_json()
    if 'name' in data:
        cat.name = data['name']
    if 'description' in data:
        cat.description = data['description']
    if 'color' in data:
        cat.color = data['color']

    db.session.commit()
    return jsonify(cat.to_dict()), 200

def delete_category(cat_id):
    cat = Category.query.get(cat_id)
    if not cat:
        return jsonify({'error': 'Categoria não encontrada'}), 404

    db.session.delete(cat)
    db.session.commit()
    return jsonify({'message': 'Categoria deletada'}), 200
