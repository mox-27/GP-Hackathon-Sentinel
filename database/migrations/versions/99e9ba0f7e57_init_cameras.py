"""Init cameras

Revision ID: 99e9ba0f7e57
Revises: 
Create Date: 2026-08-27 11:38:52.474282

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = '99e9ba0f7e57'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table('cameras',
    sa.Column('id', sa.String(), nullable=False),
    sa.Column('number', sa.Integer(), nullable=True),
    sa.Column('name', sa.String(), nullable=True),
    sa.Column('location', sa.String(), nullable=True),
    sa.Column('sentinel_live', sa.Boolean(), nullable=True),
    sa.Column('sentinel_codec', sa.String(), nullable=True),
    sa.Column('sentinel_width', sa.Integer(), nullable=True),
    sa.Column('sentinel_height', sa.Integer(), nullable=True),
    sa.Column('sentinel_fps', sa.Float(), nullable=True),
    sa.Column('sentinel_bitrate_kbps', sa.Integer(), nullable=True),
    sa.Column('sentinel_bits_per_pixel', sa.Float(), nullable=True),
    sa.Column('rtsp_url', sa.String(), nullable=True),
    sa.Column('webrtc_url', sa.String(), nullable=True),
    sa.Column('hls_live_url', sa.String(), nullable=True),
    sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
    sa.Column('updated_at', sa.DateTime(timezone=True), nullable=True),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_cameras_id'), 'cameras', ['id'], unique=False)


def downgrade() -> None:
    op.drop_index(op.f('ix_cameras_id'), table_name='cameras')
    op.drop_table('cameras')
