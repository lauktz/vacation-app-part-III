from db_config import get_db_connection

class Like:
    @staticmethod
    def get_db_connection():
        return get_db_connection()

    @staticmethod
    def create_table():
        connection = Like.get_db_connection()
        cursor = connection.cursor()
        sql = '''
            CREATE TABLE IF NOT EXISTS likes (
                user_id INT,
                vacation_id INT,
                PRIMARY KEY (user_id, vacation_id),
                FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
                FOREIGN KEY (vacation_id) REFERENCES vacations(vacation_id) ON DELETE CASCADE
            )
        '''
        cursor.execute(sql)
        cursor.close()
        connection.close()

    @staticmethod
    def add_like(user_id, vacation_id):
        connection = Like.get_db_connection()
        cursor = connection.cursor()
        sql = 'INSERT IGNORE INTO likes (user_id, vacation_id) VALUES (%s, %s)'
        cursor.execute(sql, (user_id, vacation_id))
        connection.commit()
        cursor.close()
        connection.close()
        return {'message': 'Like added'}

    @staticmethod
    def remove_like(user_id, vacation_id):
        connection = Like.get_db_connection()
        cursor = connection.cursor()
        sql = 'DELETE FROM likes WHERE user_id = %s AND vacation_id = %s'
        cursor.execute(sql, (user_id, vacation_id))
        connection.commit()
        cursor.close()
        connection.close()
        return {'message': 'Like removed'}

    @staticmethod
    def get_likes_by_user(user_id):
        connection = Like.get_db_connection()
        cursor = connection.cursor()
        sql = 'SELECT vacation_id FROM likes WHERE user_id = %s'
        cursor.execute(sql, (user_id,))
        likes = cursor.fetchall()
        cursor.close()
        connection.close()
        return [vacation_id[0] for vacation_id in likes]

    @staticmethod
    def get_likes_count_for_vacations():
        connection = Like.get_db_connection()
        cursor = connection.cursor()
        sql = 'SELECT vacation_id, COUNT(user_id) as like_count FROM likes GROUP BY vacation_id'
        cursor.execute(sql)
        rows = cursor.fetchall()
        cursor.close()
        connection.close()
        return {vacation_id: like_count for vacation_id, like_count in rows}
