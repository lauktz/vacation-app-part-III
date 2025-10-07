
from db_config import get_db_connection

class User:
    @staticmethod
    def get_db_connection():
        return get_db_connection()

    @staticmethod
    def create_table():
        connection = User.get_db_connection()
        cursor = connection.cursor()
        sql = '''
            CREATE TABLE IF NOT EXISTS users (
            user_id INT PRIMARY KEY AUTO_INCREMENT,
            first_name VARCHAR(100) NOT NULL,
            last_name VARCHAR(100) NOT NULL,
            email VARCHAR(255) NOT NULL UNIQUE,
            password VARCHAR(255) NOT NULL,
            role_id INT NOT NULL,
            FOREIGN KEY (role_id) REFERENCES roles(role_id) ON DELETE CASCADE
            )
        '''
        cursor.execute(sql)
        cursor.close()
        connection.close()

    @staticmethod
    def create_user(first_name, last_name, email, password, role_id):
        connection = User.get_db_connection()
        cursor = connection.cursor()
        sql = '''
            INSERT INTO users (first_name, last_name, email, password, role_id)
            VALUES (%s, %s, %s, %s, %s)
        '''
        cursor.execute(sql, (first_name, last_name, email, password, role_id))
        user_id = cursor.lastrowid
        connection.commit()
        cursor.close()
        connection.close()
        return {
            'user_id': user_id,
            'first_name': first_name,
            'last_name': last_name,
            'email': email,
            'password': password,
            'role_id': role_id
        }

    @staticmethod
    def get_all_users():
        connection = User.get_db_connection()
        cursor = connection.cursor(dictionary=True)
        sql = 'SELECT user_id, first_name, last_name, email, role_id FROM users'
        cursor.execute(sql)
        users = cursor.fetchall()
        cursor.close()
        connection.close()
        return users

    @staticmethod
    def get_user_by_id(user_id):
        connection = User.get_db_connection()
        cursor = connection.cursor(dictionary=True)
        sql = 'SELECT user_id, first_name, last_name, email, role_id FROM users WHERE user_id = %s'
        cursor.execute(sql, (user_id,))
        user = cursor.fetchone()
        cursor.close()
        connection.close()
        return user

    @staticmethod
    def get_user_by_email(email):
        connection = User.get_db_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
        user = cursor.fetchone()
        cursor.close()
        connection.close()
        return user

    @staticmethod
    def delete_user(user_id):
        connection = User.get_db_connection()
        cursor = connection.cursor()
        cursor.execute('DELETE FROM users WHERE user_id = %s', (user_id,))
        connection.commit()
        cursor.close()
        connection.close()
        return {'message': 'User deleted successfully'}
        
    @staticmethod
    def update_user(user_id, first_name, last_name, email, password, role_id):
        connection = User.get_db_connection()
        cursor = connection.cursor()
        cursor.execute('''
            UPDATE users
            SET first_name = %s, last_name = %s, email = %s, password = %s, role_id = %s
            WHERE user_id = %s
        ''', (first_name, last_name, email, password, role_id, user_id))
        connection.commit()
        cursor.close()
        connection.close()
        return {'message': 'User updated successfully'}