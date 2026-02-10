"""Database management utilities"""
from sqlalchemy import text
from app.infrastructure.database import engine, Base, SessionLocal
from app.infrastructure.models import UserModel

def create_tables():
    """Create all tables in the database"""
    Base.metadata.create_all(bind=engine)
    print("✓ Database tables created successfully")

def run_migrations():
    """Run Alembic migrations"""
    import subprocess
    result = subprocess.run(["alembic", "upgrade", "head"], cwd=".")
    if result.returncode == 0:
        print("✓ Migrations applied successfully")
    else:
        print("✗ Migration failed")

def migrate_version(version: str):
    """Migrate to a specific version"""
    import subprocess
    result = subprocess.run(["alembic", "upgrade", version], cwd=".")
    if result.returncode == 0:
        print(f"✓ Migrated to version {version}")
    else:
        print(f"✗ Migration to {version} failed")

def drop_tables():
    """Drop all tables from the database"""
    Base.metadata.drop_all(bind=engine)
    print("✓ All tables dropped successfully")

def reset_database():
    """Reset the database (drop and recreate all tables)"""
    drop_tables()
    create_tables()
    print("✓ Database reset successfully")

def show_db_info():
    """Show database information"""
    db = SessionLocal()
    try:
        result = db.execute(text("SELECT COUNT(*) as user_count FROM users"))
        user_count = result.scalar()
        print(f"Total users in database: {user_count}")
    except Exception as e:
        print(f"Database info: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python database_utils.py <command>")
        print("Commands:")
        print("  create    - Create all tables")
        print("  drop      - Drop all tables")
        print("  reset     - Reset database (drop and recreate)")
        print("  migrate   - Run migrations")
        print("  info      - Show database info")
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == "create":
        create_tables()
    elif command == "drop":
        drop_tables()
    elif command == "reset":
        reset_database()
    elif command == "migrate":
        run_migrations()
    elif command == "info":
        show_db_info()
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)
