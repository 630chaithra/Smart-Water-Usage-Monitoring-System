
# Smart Water Usage Monitoring System

## Project Overview

The Smart Water Usage Monitoring System is a Python-based desktop application developed using Tkinter and MySQL.

The application helps users record, monitor, and analyze their daily water consumption. It provides a centralized way to store water usage information and view consumption records.

The system also includes dashboard statistics, graphical analysis, alerts, anomaly detection, and report export functionality.

## Features

- Add and store daily water usage records.
- View previously saved water consumption records.
- Validate user inputs before saving records.
- Calculate total water consumption.
- Display average and highest water usage statistics.
- Analyze water consumption patterns.
- Detect unusual water usage patterns.
- Generate water usage alerts.
- Export water usage reports to Excel and PDF.
- Display graphical water consumption dashboards.
- Set daily water consumption targets.
- Filter water usage records by date.
- Store records in a MySQL database.

## Technologies Used

### Programming Language
- Python

### GUI Development
- Tkinter

### Database
- MySQL
- MySQL Connector

### Data Visualization
- Matplotlib

### Data Handling
- Pandas
- NumPy

### Development Tools
- Visual Studio Code
- MySQL Workbench
- Git
- GitHub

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
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd Smart-Water-Usage-Monitoring-System
```

### 3. Install Required Dependencies

```bash
pip install mysql-connector-python pandas numpy matplotlib openpyxl reportlab
```

### 4. Configure MySQL Database

- Install and start MySQL Server.
- Create a database named `smart_water_monitoring`.
- Configure your database credentials using environment variables.
- Ensure the required database table is created.

### 5. Run the Application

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
