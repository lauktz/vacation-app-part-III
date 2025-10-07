from db_config import get_db_connection

class Role:
    @staticmethod
    def get_db_connection():
        return get_db_connection()
    
    @staticmethod
    def create_table():
        connection = Role.get_db_connection()
        cursor = connection.cursor()
        sql = '''
            CREATE TABLE IF NOT EXISTS roles (
            role_id INT PRIMARY KEY AUTO_INCREMENT,
            role_description VARCHAR(50) NOT NULL
            )
            '''
        cursor.execute(sql)
        cursor.close()
        connection.close()

    @staticmethod
    def insert_default_roles():
        connection = Role.get_db_connection()
        cursor = connection.cursor()
        sql = 'INSERT INTO roles (role_description) VALUES (%s)'
        roles = ['Admin', 'User']
        for role in roles:
            cursor.execute('SELECT * FROM roles WHERE role_description = %s', (role,))
            if cursor.fetchone() is None:
                cursor.execute(sql, (role,))
        connection.commit()
        cursor.close()
        connection.close()