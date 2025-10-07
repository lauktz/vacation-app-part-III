from db_config import get_db_connection

class Country:
    @staticmethod
    def get_db_connection():
        return get_db_connection()

    @staticmethod
    def create_table():
        print("Creating countries table...")
        connection = Country.get_db_connection()
        cursor = connection.cursor()
        sql = '''
            CREATE TABLE IF NOT EXISTS countries (
                country_id INT PRIMARY KEY AUTO_INCREMENT,
                country_name VARCHAR(100) NOT NULL UNIQUE
            )
        '''
        cursor.execute(sql)
        cursor.close()
        connection.close()

    @staticmethod
    def insert_default_countries():
        countries = [
            'Italy', 'Spain', 'France', 'Greece', 'Japan',
            'Argentina', 'Brazil', 'Mexico', 'Portugal', 'Thailand'
        ]

        connection = Country.get_db_connection()
        cursor = connection.cursor()
        for name in countries:
            cursor.execute('SELECT * FROM countries WHERE country_name = %s', (name,))
            if cursor.fetchone() is None:
                cursor.execute('INSERT INTO countries (country_name) VALUES (%s)', (name,))
        connection.commit()
        cursor.close()
        connection.close()

    @staticmethod
    def get_all_countries():
        connection = Country.get_db_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute('SELECT * FROM countries')
        countries = cursor.fetchall()
        cursor.close()
        connection.close()
        return countries

    @staticmethod
    def add_country(country_name):
        connection = Country.get_db_connection()
        cursor = connection.cursor()
        # Check if country already exists
        cursor.execute('SELECT * FROM countries WHERE country_name = %s', (country_name,))
        if cursor.fetchone() is not None:
            cursor.close()
            connection.close()
            raise ValueError(f"Country '{country_name}' already exists")
        
        cursor.execute('INSERT INTO countries (country_name) VALUES (%s)', (country_name,))
        connection.commit()
        country_id = cursor.lastrowid
        cursor.close()
        connection.close()
        return {'country_id': country_id, 'country_name': country_name}
