
from database import connect_db


# =====================================
# TOTAL WATER CONSUMPTION
# =====================================

def get_total_water_usage():

    connection = connect_db()

    if connection is None:
        return 0

    cursor = None

    try:
        cursor = connection.cursor()

        query = "SELECT SUM(water_used) FROM water_usage"

        cursor.execute(query)

        result = cursor.fetchone()

        return result[0] if result[0] is not None else 0

    except Exception as error:
        print("Error fetching total water usage:", error)
        return 0

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()


# =====================================
# WATER USAGE STATISTICS
# =====================================

def get_water_usage_statistics():

    connection = connect_db()

    if connection is None:
        return 0, 0, 0

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
        SELECT
            COUNT(*),
            AVG(water_used),
            MAX(water_used)
        FROM water_usage
        """

        cursor.execute(query)

        result = cursor.fetchone()

        total_records = result[0] or 0
        average_usage = result[1] or 0
        highest_usage = result[2] or 0

        return total_records, average_usage, highest_usage

    except Exception as error:
        print("Statistics error:", error)
        return 0, 0, 0

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()
        
# =====================================
# DAILY WATER USAGE DATA
# =====================================

def get_daily_water_usage():

    connection = connect_db()

    if connection is None:
        return []

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
        SELECT usage_date, SUM(water_used)
        FROM water_usage
        GROUP BY usage_date
        ORDER BY usage_date
        """

        cursor.execute(query)

        records = cursor.fetchall()

        return records

    except Exception as error:
        print("Daily usage error:", error)
        return []

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()
        
# =====================================
# WEEKLY WATER USAGE DATA
# =====================================

def get_weekly_water_usage():

    connection = connect_db()

    if connection is None:
        return []

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
        SELECT
            YEARWEEK(usage_date, 1),
            SUM(water_used)
        FROM water_usage
        GROUP BY YEARWEEK(usage_date, 1)
        ORDER BY YEARWEEK(usage_date, 1)
        """

        cursor.execute(query)

        records = cursor.fetchall()

        return records

    except Exception as error:
        print("Weekly usage error:", error)
        return []

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()
        
# =====================================
# MONTHLY WATER USAGE DATA
# =====================================

def get_monthly_water_usage():

    connection = connect_db()

    if connection is None:
        return []

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
        SELECT
            DATE_FORMAT(usage_date, '%Y-%m'),
            SUM(water_used)
        FROM water_usage
        GROUP BY DATE_FORMAT(usage_date, '%Y-%m')
        ORDER BY DATE_FORMAT(usage_date, '%Y-%m')
        """

        cursor.execute(query)

        records = cursor.fetchall()

        return records

    except Exception as error:
        print("Monthly usage error:", error)
        return []

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()



