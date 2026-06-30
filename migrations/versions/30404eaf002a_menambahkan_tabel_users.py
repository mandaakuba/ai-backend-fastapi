"""Menambahkan tabel users

Revision ID: 30404eaf002a
Revises: bcf45a84dcd6
Create Date: 2026-06-29 20:06:11.830578

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '30404eaf002a'
down_revision: Union[str, Sequence[str], None] = 'bcf45a84dcd6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # 1. Bikin tabel users baru
    op.create_table('users',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('username', sa.String(), nullable=False),
        sa.Column('hashed_password', sa.String(), nullable=False),
        sa.PrimaryKeyConstraint('id')
    )
    
    # 2. Bikin Index biar pencarian user cepet dan username nggak boleh kembar (Unique)
    op.create_index(op.f('ix_users_id'), 'users', ['id'], unique=False)
    op.create_index(op.f('ix_users_username'), 'users', ['username'], unique=True)


def downgrade() -> None:
    # 1. Hapus Index dan Tabel users (Kalau mau rollback)
    op.drop_index(op.f('ix_users_username'), table_name='users')
    op.drop_index(op.f('ix_users_id'), table_name='users')
    op.drop_table('users')