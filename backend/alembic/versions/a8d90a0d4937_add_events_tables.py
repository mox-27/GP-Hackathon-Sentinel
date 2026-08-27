"""Add events tables

Revision ID: a8d90a0d4937
Revises: 
Create Date: 2026-08-27 12:19:46.099346

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = 'a8d90a0d4937'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

def upgrade() -> None:
    op.create_table('intelligence_events',
    sa.Column('event_id', sa.String(), nullable=False),
    sa.Column('event_type', sa.String(), nullable=True),
    sa.Column('camera_id', sa.String(), nullable=True),
    sa.Column('stream_session_id', sa.String(), nullable=True),
    sa.Column('track_id', sa.Integer(), nullable=True),
    sa.Column('timestamp', sa.DateTime(timezone=True), nullable=True),
    sa.Column('source', sa.String(), nullable=True),
    sa.Column('payload', sa.JSON(), nullable=True),
    sa.Column('schema_version', sa.Integer(), nullable=True),
    sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
    sa.PrimaryKeyConstraint('event_id')
    )
    op.create_index(op.f('ix_intelligence_events_camera_id'), 'intelligence_events', ['camera_id'], unique=False)
    op.create_index(op.f('ix_intelligence_events_event_id'), 'intelligence_events', ['event_id'], unique=False)
    op.create_index(op.f('ix_intelligence_events_event_type'), 'intelligence_events', ['event_type'], unique=False)
    op.create_index(op.f('ix_intelligence_events_stream_session_id'), 'intelligence_events', ['stream_session_id'], unique=False)
    op.create_index(op.f('ix_intelligence_events_timestamp'), 'intelligence_events', ['timestamp'], unique=False)
    
    op.create_table('vehicle_observations',
    sa.Column('observation_id', sa.String(), nullable=False),
    sa.Column('camera_id', sa.String(), nullable=True),
    sa.Column('stream_session_id', sa.String(), nullable=True),
    sa.Column('track_id', sa.Integer(), nullable=True),
    sa.Column('timestamp', sa.DateTime(timezone=True), nullable=True),
    sa.Column('vehicle_class', sa.String(), nullable=True),
    sa.Column('plate', sa.String(), nullable=True),
    sa.Column('normalized_plate', sa.String(), nullable=True),
    sa.Column('detection_confidence', sa.Float(), nullable=True),
    sa.Column('plate_detection_confidence', sa.Float(), nullable=True),
    sa.Column('ocr_confidence', sa.Float(), nullable=True),
    sa.Column('association_confidence', sa.Float(), nullable=True),
    sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
    sa.PrimaryKeyConstraint('observation_id')
    )
    op.create_index(op.f('ix_vehicle_observations_camera_id'), 'vehicle_observations', ['camera_id'], unique=False)
    op.create_index(op.f('ix_vehicle_observations_normalized_plate'), 'vehicle_observations', ['normalized_plate'], unique=False)
    op.create_index(op.f('ix_vehicle_observations_observation_id'), 'vehicle_observations', ['observation_id'], unique=False)
    op.create_index(op.f('ix_vehicle_observations_stream_session_id'), 'vehicle_observations', ['stream_session_id'], unique=False)
    op.create_index(op.f('ix_vehicle_observations_timestamp'), 'vehicle_observations', ['timestamp'], unique=False)
    op.create_index(op.f('ix_vehicle_observations_track_id'), 'vehicle_observations', ['track_id'], unique=False)


def downgrade() -> None:
    op.drop_table('vehicle_observations')
    op.drop_table('intelligence_events')
