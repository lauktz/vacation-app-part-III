from flask import jsonify
from datetime import datetime
from db_config import get_db_connection

class StatisticsController:

    @staticmethod
    def get_db_connection():
        return get_db_connection()

    @staticmethod
    def get_vacation_stats():
        """
        Returns statistics about past, ongoing, and future vacations.
        Example: { "past_vacations": 12, "on_going_vacations": 7, "future_vacations": 15 }
        """
        try:
            today = datetime.today().date().isoformat()
            
            connection = StatisticsController.get_db_connection()
            cursor = connection.cursor()
            
            # Count past vacations (end_date < today)
            cursor.execute("SELECT COUNT(*) FROM vacations WHERE end_date < %s", (today,))
            past_count = cursor.fetchone()[0]
            
            # Count ongoing vacations (start_date <= today AND end_date >= today)
            cursor.execute(
                "SELECT COUNT(*) FROM vacations WHERE start_date <= %s AND end_date >= %s",
                (today, today)
            )
            ongoing_count = cursor.fetchone()[0]
            
            # Count future vacations (start_date > today)
            cursor.execute("SELECT COUNT(*) FROM vacations WHERE start_date > %s", (today,))
            future_count = cursor.fetchone()[0]
            
            cursor.close()
            connection.close()
            
            return jsonify({
                'past_vacations': past_count,
                'on_going_vacations': ongoing_count,
                'future_vacations': future_count
            }), 200
                
        except Exception as e:
            return jsonify({'error': str(e)}), 500

    @staticmethod
    def get_total_users():
        """
        Returns the total number of users in the system.
        Example: { "total_users": 37 }
        """
        try:
            connection = StatisticsController.get_db_connection()
            cursor = connection.cursor()
            cursor.execute("SELECT COUNT(*) FROM users")
            total_users = cursor.fetchone()[0]
            cursor.close()
            connection.close()
            
            return jsonify({'total_users': total_users}), 200
                
        except Exception as e:
            return jsonify({'error': str(e)}), 500

    @staticmethod
    def get_total_likes():
        """
        Returns the total number of likes in the system.
        Example: { "total_likes": 84 }
        """
        try:
            connection = StatisticsController.get_db_connection()
            cursor = connection.cursor()
            cursor.execute("SELECT COUNT(*) FROM likes")
            total_likes = cursor.fetchone()[0]
            cursor.close()
            connection.close()
            
            return jsonify({'total_likes': total_likes}), 200
                
        except Exception as e:
            return jsonify({'error': str(e)}), 500

    @staticmethod
    def get_likes_per_destination():
        """
        Returns an array showing the distribution of likes per vacation destination.
        Example: [
            { "destination": "Rome", "likes": 3 },
            { "destination": "Rhodes", "likes": 8 }
        ]
        """
        try:
            connection = StatisticsController.get_db_connection()
            cursor = connection.cursor()
            
            # Join vacations with likes to get destination and count likes
            sql = '''
                SELECT 
                    COALESCE(v.destination, c.country_name) as destination,
                    COUNT(l.vacation_id) as likes
                FROM vacations v
                LEFT JOIN countries c ON v.country_id = c.country_id
                LEFT JOIN likes l ON v.vacation_id = l.vacation_id
                GROUP BY v.vacation_id, v.destination, c.country_name
                HAVING likes > 0
                ORDER BY likes DESC
            '''
            cursor.execute(sql)
            rows = cursor.fetchall()
            
            result = [
                {'destination': row[0], 'likes': row[1]}
                for row in rows
            ]
            
            cursor.close()
            connection.close()
            
            return jsonify(result), 200
                
        except Exception as e:
            return jsonify({'error': str(e)}), 500

