"""add User - role

Revision ID: f761e530898f
Revises: 15dba378aef2
Create Date: 2026-08-17 ...

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = 'f761e530898f'
down_revision = '15dba378aef2'
branch_labels = None
depends_on = None

def upgrade():
    # Сначала создаем ENUM тип
    op.execute("CREATE TYPE role AS ENUM ('user', 'admin')")
    
    # Добавляем колонку с созданным типом
    op.add_column('user', 
        sa.Column('role', 
            sa.Enum('user', 'admin', name='role', create_type=False), 
            nullable=False, 
            server_default='user'
        )
    )

def downgrade():
    # Удаляем колонку
    op.drop_column('user', 'role')
    
    # Удаляем ENUM тип
    op.execute("DROP TYPE role")