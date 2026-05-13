from logging.config import fileConfig
from sqlalchemy import engine_from_config
from sqlalchemy import pool
from alembic import context

# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config

# Interpret the config file for Python logging.
fileConfig(config.config_file_name)

# add your model's MetaData object here
# from app.models import Base
# target_metadata = Base.metadata

target_metadata = None

def run_migrations_offline():
    raise NotImplementedError("Use alembic with proper SQLAlchemy URL")


def run_migrations_online():
    raise NotImplementedError("Configure engine and run migrations")


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
