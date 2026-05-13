"""initial schema

Revision ID: 0001_initial_schema
Revises: 
Create Date: 2026-05-13
"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = '0001_initial_schema'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        'personnel',
        sa.Column('employee_id', sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column('employee_number', sa.String(length=50), nullable=False, unique=True, index=True),
        sa.Column('full_name', sa.String(length=255), nullable=False),
        sa.Column('email', sa.String(length=255), nullable=True),
        sa.Column('phone_number', sa.String(length=50), nullable=True),
        sa.Column('role_classification', sa.String(length=50), nullable=False),
        sa.Column('crew_assignment', sa.String(length=50), nullable=True),
        sa.Column('qualification_matrix', sa.JSON(), nullable=True),
        sa.Column('shutdown_certified', sa.Boolean(), nullable=True),
        sa.Column('medical_expiry', sa.Date(), nullable=True),
        sa.Column('overtime_hours_30d', sa.Integer(), nullable=True),
        sa.Column('active_status', sa.Boolean(), nullable=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.func.now()),
        sa.Column('updated_at', sa.DateTime(), server_default=sa.func.now(), onupdate=sa.func.now()),
    )

    op.create_table(
        'shift_code',
        sa.Column('code', sa.String(length=10), primary_key=True),
        sa.Column('description', sa.String(length=255), nullable=True),
        sa.Column('operational_state', sa.String(length=100), nullable=True),
        sa.Column('payable', sa.Boolean(), nullable=True),
        sa.Column('payable_hours', sa.Integer(), nullable=True),
        sa.Column('overtime_eligible', sa.Boolean(), nullable=True),
        sa.Column('counts_as_rest', sa.Boolean(), nullable=True),
        sa.Column('activation_possible', sa.Boolean(), nullable=True),
        sa.Column('fatigue_category', sa.String(length=50), nullable=True),
    )

    op.create_table(
        'shift_instances',
        sa.Column('shift_instance_id', sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column('employee_id', sa.Integer(), nullable=True),
        sa.Column('roster_date', sa.Date(), nullable=False),
        sa.Column('shift_code', sa.String(length=10), nullable=False),
        sa.Column('start_datetime_utc', sa.DateTime(), nullable=False),
        sa.Column('end_datetime_utc', sa.DateTime(), nullable=False),
        sa.Column('timezone', sa.String(length=50), nullable=True),
        sa.Column('revision_number', sa.Integer(), nullable=True),
        sa.Column('source_type', sa.String(length=50), nullable=True),
        sa.Column('activated_from_sc', sa.Boolean(), nullable=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.func.now()),
    )

    op.create_table(
        'revision_event',
        sa.Column('id', sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column('entity_type', sa.String(length=100), nullable=False),
        sa.Column('entity_id', sa.String(length=100), nullable=True),
        sa.Column('payload', sa.JSON(), nullable=False),
        sa.Column('created_by', sa.String(length=100), nullable=False),
        sa.Column('created_at', sa.DateTime(), server_default=sa.func.now()),
        sa.Column('revision_number', sa.Integer(), nullable=False),
    )

    op.create_table(
        'shift_exceptions',
        sa.Column('exception_id', sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column('employee_id', sa.Integer(), nullable=False),
        sa.Column('roster_date', sa.Date(), nullable=False),
        sa.Column('original_shift_code', sa.String(length=10), nullable=True),
        sa.Column('override_shift_code', sa.String(length=10), nullable=True),
        sa.Column('reason_code', sa.String(length=10), nullable=False),
        sa.Column('comments', sa.String(length=500), nullable=True),
        sa.Column('created_by', sa.String(length=100), nullable=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.func.now()),
        sa.Column('updated_at', sa.DateTime(), server_default=sa.func.now(), onupdate=sa.func.now()),
    )

    op.create_table(
        'audit_log',
        sa.Column('audit_id', sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column('user_id', sa.String(length=100), nullable=True),
        sa.Column('action_type', sa.String(length=100), nullable=True),
        sa.Column('entity_type', sa.String(length=100), nullable=True),
        sa.Column('entity_id', sa.String(length=100), nullable=True),
        sa.Column('previous_value', sa.JSON(), nullable=True),
        sa.Column('new_value', sa.JSON(), nullable=True),
        sa.Column('ip_address', sa.String(length=100), nullable=True),
        sa.Column('timestamp', sa.DateTime(), server_default=sa.func.now()),
    )

    op.create_table(
        'simulation_runs',
        sa.Column('simulation_id', sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column('name', sa.String(length=255), nullable=True),
        sa.Column('created_by', sa.String(length=100), nullable=True),
        sa.Column('start_date', sa.Date(), nullable=True),
        sa.Column('end_date', sa.Date(), nullable=True),
        sa.Column('scenario_payload', sa.JSON(), nullable=True),
        sa.Column('solver_result', sa.JSON(), nullable=True),
        sa.Column('risk_score', sa.Float(), nullable=True),
        sa.Column('created_at', sa.DateTime(), server_default=sa.func.now()),
    )


def downgrade():
    op.drop_table('simulation_runs')
    op.drop_table('audit_log')
    op.drop_table('shift_exceptions')
    op.drop_table('revision_event')
    op.drop_table('shift_instances')
    op.drop_table('shift_code')
    op.drop_table('personnel')
