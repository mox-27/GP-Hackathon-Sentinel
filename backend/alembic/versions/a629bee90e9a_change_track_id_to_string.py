"""change track_id to string

Revision ID: a629bee90e9a
Revises: a8d90a0d4937
Create Date: 2026-08-28 05:13:41.733830

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = 'a629bee90e9a'
down_revision: Union[str, None] = 'a8d90a0d4937'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.alter_column('intelligence_events', 'track_id',
               existing_type=sa.INTEGER(),
               type_=sa.String(),
               existing_nullable=True)
    op.alter_column('vehicle_observations', 'track_id',
               existing_type=sa.INTEGER(),
               type_=sa.String(),
               existing_nullable=True)


def downgrade() -> None:
    op.alter_column('vehicle_observations', 'track_id',
               existing_type=sa.String(),
               type_=sa.INTEGER(),
               existing_nullable=True)
    op.alter_column('intelligence_events', 'track_id',
               existing_type=sa.String(),
               type_=sa.INTEGER(),
               existing_nullable=True)
