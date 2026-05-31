from sqlalchemy.orm import declarative_base

# Declarative Base is separated into its own module so it can be imported
# without requiring a DATABASE_URL at import time (used by Alembic autogenerate).
Base = declarative_base()
