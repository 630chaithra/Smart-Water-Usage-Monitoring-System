
from database import connect_db
import numpy as np
from sklearn.ensemble import IsolationForest


def detect_anomalies():

    connection = connect_db()

    if connection is None:
        print("Database connection failed")
        return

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

        if len(records) < 5:
            print("At least 5 days of water usage data are required.")
            return

        dates = [str(record[0]) for record in records]

        usage = np.array(
            [float(record[1]) for record in records]
        ).reshape(-1, 1)

    except Exception as error:
        print("Error:", error)
        return

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()

    # Machine Learning Model
    model = IsolationForest(
        contamination=0.1,
        random_state=42
    )

    predictions = model.fit_predict(usage)

    print("\nWater Usage Anomaly Detection Results")

    for date, water, prediction in zip(
        dates, usage.flatten(), predictions
    ):

        if prediction == -1:
            print(
                date,
                "-",
                water,
                "Litres: Possible unusual consumption detected!"
            )
        else:
            print(
                date,
                "-",
                water,
                "Litres: Normal consumption"
            )


if __name__ == "__main__":
    detect_anomalies()
