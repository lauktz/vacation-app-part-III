import mysql.connector
from mysql.connector import pooling
import os

# Database configuration
DB_CONFIG = {
    'host': os.environ.get('DB_HOST', 'localhost'),
    'user': os.environ.get('DB_USER', 'root'),
    'password': os.environ.get('DB_PASSWORD', 'root'),
    'database': os.environ.get('DB_NAME', 'vacations_db'),
    'port': int(os.environ.get('DB_PORT', 3306))
}

# Create connection pool for better performance
connection_pool = pooling.MySQLConnectionPool(
    pool_name="vacation_pool",
    pool_size=5,
    **DB_CONFIG
)

def get_db_connection():
    """Get a connection from the pool"""
    return connection_pool.get_connection()

def init_database():
    """Initialize database - create database if it doesn't exist"""
    try:
        # Connect without specifying database first
        temp_config = DB_CONFIG.copy()
        db_name = temp_config.pop('database')
        
        connection = mysql.connector.connect(**temp_config)
        cursor = connection.cursor()
        
        # Create database if it doesn't exist
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")
        cursor.execute(f"USE {db_name}")
        
        cursor.close()
        connection.close()
        
        print(f"Database '{db_name}' is ready")
        return True
    except Exception as e:
        print(f"Error initializing database: {e}")
        return False

