# Smart Water Usage Monitoring System

## Project Overview

The Smart Water Usage Monitoring System is a Python-based desktop application developed using Tkinter and MySQL.

The application helps users record, monitor, and analyze their daily water consumption. It provides a centralized way to store water usage information and view consumption records.

It also includes dashboard statistics, graphical analysis, alerts, anomaly detection, daily water targets, and report export functionality.

## Features

- Add and store daily water usage records.
- View previously saved water consumption records.
- Validate user inputs before saving records.
- Calculate total, average, and highest water consumption.
- Analyze water consumption patterns.
- Detect unusual water usage patterns.
- Generate water usage alerts.
- Export water usage reports to Excel and PDF.
- Display graphical water consumption dashboards.
- Set daily water consumption targets.
- Filter water usage records by date.
- Store records in a MySQL database.

## Technologies Used

- **Programming Language:** Python
- **GUI Development:** Tkinter
- **Database:** MySQL, MySQL Connector
- **Data Visualization:** Matplotlib
- **Data Handling:** Pandas, NumPy
- **Machine Learning:** Scikit-learn
- **Excel Export:** OpenPyXL
- **PDF Export:** ReportLab
- **Environment Configuration:** python-dotenv
- **Development Tools:** Visual Studio Code, MySQL Workbench, Git, GitHub

## Project Structure

```text
Smart-Water-Usage-Monitoring-System/
│
├── main.py
├── database.py
├── water_usage.py
├── water_target.py
├── view_records.py
├── analysis.py
├── alerts.py
├── anomaly_detection.py
├── excel_export.py
├── pdf_export.py
├── dashboard_stats.py
├── graphical_dashboard.py
├── date_filter.py
├── test_connection.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/630chaithra/Smart-Water-Usage-Monitoring-System.git
```

### 2. Navigate to the Project Folder

```bash
cd Smart-Water-Usage-Monitoring-System
```

### 3. Install Required Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure the MySQL Database

- Install and start MySQL Server.
- Create a database named `smart_water_monitoring`.
- Create a table named `water_usage` using the following SQL query:

```sql
CREATE DATABASE smart_water_monitoring;

USE smart_water_monitoring;

CREATE TABLE water_usage (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_name VARCHAR(100),
    usage_date DATE,
    water_used DECIMAL(10,2),
    location VARCHAR(100),
    notes TEXT
);
```

### 5. Configure Environment Variables

Create a `.env` file in the project folder and add your own MySQL connection details:

```env
DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=smart_water_monitoring
```

Replace the example password with your local MySQL password.

**Important:** Do not upload your `.env` file or database credentials to GitHub.

### 6. Run the Application

```bash
python main.py
```

## Project Objective

The objective of this project is to help users monitor and manage their water consumption through a simple desktop application.

It aims to:

- Maintain daily water usage records.
- Help users understand their consumption patterns.
- Identify unusual water usage.
- Encourage responsible water consumption.
- Provide reports and graphical insights for better monitoring.

## Future Enhancements

- Real-time water meter integration.
- Cloud-based data storage.
- User authentication and access control.
- Automated notifications for unusual consumption.