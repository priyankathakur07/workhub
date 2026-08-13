"""replace employee role with developer

Revision ID: 7309866b5b8a
Revises: 038f5e880816
Create Date: 2026-08-13 10:38:40.032076

"""

from typing import Sequence, Union

from alembic import op


revision: str = "7309866b5b8a"
down_revision: Union[str, Sequence[str], None] = "038f5e880816"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute(
        "ALTER TYPE user_role RENAME VALUE 'employee' TO 'developer'"
    )


def downgrade() -> None:
    op.execute(
        "ALTER TYPE user_role RENAME VALUE 'developer' TO 'employee'"
    )