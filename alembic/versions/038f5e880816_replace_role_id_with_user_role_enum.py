"""replace role id with user role enum

Revision ID: 038f5e880816
Revises: 2fa21da7e1f5
Create Date: 2026-08-13 10:20:51.870483

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '038f5e880816'
down_revision: Union[str, Sequence[str], None] = '2fa21da7e1f5'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # 1. Create PostgreSQL enum type
    user_role = sa.Enum(
        'admin',
        'manager',
        'employee',
        name='user_role'
    )
    user_role.create(op.get_bind())

    # 2. Add role column temporarily as nullable
    op.add_column(
        'users',
        sa.Column(
            'role',
            user_role,
            nullable=True
        )
    )

    # 3. Give existing users a default role
    op.execute(
        "UPDATE users SET role = 'employee' WHERE role IS NULL"
    )

    # 4. Make role required
    op.alter_column(
        'users',
        'role',
        nullable=False
    )

    # 5. Remove old foreign-key relationship
    op.drop_constraint(
        op.f('users_role_id_fkey'),
        'users',
        type_='foreignkey'
    )

    # 6. Remove old role_id column
    op.drop_column(
        'users',
        'role_id'
    )

    # 7. Remove old roles table
    op.drop_table('roles')
    # ### end Alembic commands ###


def downgrade() -> None:
    # Recreate roles table
    op.create_table(
        'roles',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(), nullable=False),
        sa.PrimaryKeyConstraint('id')
    )

    # Recreate role_id
    op.add_column(
        'users',
        sa.Column(
            'role_id',
            sa.Integer(),
            nullable=True
        )
    )

    op.create_foreign_key(
        op.f('users_role_id_fkey'),
        'users',
        'roles',
        ['role_id'],
        ['id']
    )

    # Remove enum role
    op.drop_column('users', 'role')

    # Remove enum type
    sa.Enum(
        'admin',
        'manager',
        'employee',
        name='user_role'
    ).drop(op.get_bind())