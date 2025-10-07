from db_config import get_db_connection

class Vacation:

    @staticmethod
    def get_db_connection():
        return get_db_connection()

    @staticmethod
    def create_table():
        connection = Vacation.get_db_connection()
        cursor = connection.cursor()
        sql = '''
            CREATE TABLE IF NOT EXISTS vacations (
                vacation_id INT PRIMARY KEY AUTO_INCREMENT,
                country_id INT NOT NULL,
                destination VARCHAR(255) DEFAULT '',
                description TEXT NOT NULL,
                start_date DATE NOT NULL,
                end_date DATE NOT NULL,
                price DECIMAL(10,2) NOT NULL,
                image_filename VARCHAR(255) NOT NULL,
                FOREIGN KEY (country_id) REFERENCES countries(country_id) ON DELETE CASCADE
            )
        '''
        cursor.execute(sql)
        cursor.close()
        connection.close()

    @staticmethod
    def add_vacation(country_id, destination, description, start_date, end_date, price, image_filename):
        connection = Vacation.get_db_connection()
        cursor = connection.cursor()
        sql = '''
            INSERT INTO vacations (country_id, destination, description, start_date, end_date, price, image_filename)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        '''
        cursor.execute(sql, (country_id, destination, description, start_date, end_date, price, image_filename))
        connection.commit()
        cursor.close()
        connection.close()
        return {'message': 'Vacation added successfully.'}

    @staticmethod
    def get_all():
        connection = Vacation.get_db_connection()
        cursor = connection.cursor(dictionary=True)
        sql = 'SELECT vacation_id, country_id, destination, description, start_date, end_date, price, image_filename FROM vacations ORDER BY start_date ASC'
        cursor.execute(sql)
        vacations = cursor.fetchall()
        cursor.close()
        connection.close()
        # Convert date objects to strings for JSON serialization
        for vacation in vacations:
            vacation['start_date'] = str(vacation['start_date'])
            vacation['end_date'] = str(vacation['end_date'])
            vacation['price'] = float(vacation['price'])
        return vacations
    @staticmethod
    def get_vacation_by_id(vacation_id):
        connection = Vacation.get_db_connection()
        cursor = connection.cursor(dictionary=True)
        sql = '''
        SELECT 
        vacation_id, 
        description, 
        start_date, 
        end_date, 
        price, 
        image_filename, 
        country_id 
        FROM vacations WHERE vacation_id = %s
        '''
        cursor.execute(sql, (vacation_id,))
        vacation = cursor.fetchone()
        cursor.close()
        connection.close()
        if vacation:
            vacation['start_date'] = str(vacation['start_date'])
            vacation['end_date'] = str(vacation['end_date'])
            vacation['price'] = float(vacation['price'])
        return vacation

    @staticmethod
    def update_vacation(vacation_id, country_id, destination, description, start_date, end_date, price, image_filename):
        connection = Vacation.get_db_connection()
        cursor = connection.cursor()
        sql = '''
            UPDATE vacations
            SET country_id = %s, destination = %s, description = %s, start_date = %s, end_date = %s, price = %s, image_filename = %s
            WHERE vacation_id = %s
        '''
        cursor.execute(sql, (country_id, destination, description, start_date, end_date, price, image_filename, vacation_id))
        connection.commit()
        cursor.close()
        connection.close()
        return {'message': 'Vacation updated successfully.'}

    @staticmethod
    def delete_vacation(vacation_id):
        connection = Vacation.get_db_connection()
        cursor = connection.cursor()
        sql = 'DELETE FROM vacations WHERE vacation_id = %s'
        cursor.execute(sql, (vacation_id,))
        connection.commit()
        cursor.close()
        connection.close()
        return {'message': 'Vacation deleted successfully.'}
