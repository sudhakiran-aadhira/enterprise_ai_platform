
"""create application tables

Revision ID: f075ffef9890
Revises: 1c34fbcc588f
Create Date: 2026-12-08 21:07:16.996402
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f075ffef9890'
down_revision: Union[str, Sequence[str], None] = '1c34fbcc588f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""

    op.create_table(
        'tenants',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('tenant_name', sa.String(length=100), nullable=False),
        sa.Column('tenant_code', sa.String(length=50), nullable=False),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('tenant_code')
    )

    op.create_index(
        op.f('ix_tenants_id'), 'tenants', ['id'], unique=False
    )

    op.create_table(
        'tenant_records',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('tenant_id', sa.Integer(), nullable=False),
        sa.Column('record_name', sa.String(length=200), nullable=False),
        sa.Column('description', sa.String(length=500), nullable=True),
        sa.ForeignKeyConstraint(['tenant_id'], ['tenants.id']),
        sa.PrimaryKeyConstraint('id')
    )

    op.create_index(
        op.f('ix_tenant_records_id'),
        'tenant_records', ['id'], unique=False
    )
    op.create_index(
        op.f('ix_tenant_records_tenant_id'),
        'tenant_records', ['tenant_id'], unique=False
    )

    op.create_table(
        'users',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('username', sa.String(length=100), nullable=False),
        sa.Column('password', sa.String(length=255), nullable=False),
        sa.Column('tenant_id', sa.Integer(), nullable=False),
        sa.ForeignKeyConstraint(['tenant_id'], ['tenants.id']),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('username')
    )

    op.create_index(
        op.f('ix_users_id'), 'users', ['id'], unique=False
    )


def downgrade() -> None:
    """Downgrade schema."""

    op.drop_index(op.f('ix_users_id'), table_name='users')
    op.drop_table('users')

    op.drop_index(
        op.f('ix_tenant_records_tenant_id'),
        table_name='tenant_records'
    )
    op.drop_index(
        op.f('ix_tenant_records_id'),
        table_name='tenant_records'
    )
    op.drop_table('tenant_records')

    op.drop_index(op.f('ix_tenants_id'), table_name='tenants')
    op.drop_table('tenants')