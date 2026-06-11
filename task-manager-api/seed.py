from src.app import create_app, db
from src.models.user import User
from src.models.category import Category
from src.models.task import Task
from datetime import datetime, timedelta

def seed_db():
    app = create_app()
    with app.app_context():
        # Limpa dados existentes
        db.drop_all()
        db.create_all()

        # Criar Usuários
        u1 = User(name='Alice', email='alice@example.com', password='password123')
        u2 = User(name='Bob', email='bob@example.com', password='password123')
        db.session.add_all([u1, u2])

        # Criar Categorias
        c1 = Category(name='Work', description='Trabalho e Projetos')
        c2 = Category(name='Personal', description='Tarefas Pessoais')
        db.session.add_all([c1, c2])

        db.session.commit()

        # Criar Tasks
        t1 = Task(
            title='Setup MVC Project',
            description='Finalizar a refatoração para o padrão MVC',
            status='in_progress',
            priority=1,
            user_id=u1.id,
            category_id=c1.id,
            due_date=datetime.utcnow() + timedelta(days=2)
        )
        t2 = Task(
            title='Comprar Café',
            description='Essencial para o desenvolvimento',
            status='pending',
            priority=3,
            user_id=u2.id,
            category_id=c2.id,
            due_date=datetime.utcnow() - timedelta(days=1)
        )
        db.session.add_all([t1, t2])
        
        db.session.commit()
        print("Banco de dados populado com sucesso (MVC Structure)!")

if __name__ == '__main__':
    seed_db()
