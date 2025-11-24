# VitalCare

VitalCare is a health monitoring platform designed specifically for the Baby Boomer generation. Utilizing wearable technology, the platform provides continuous monitoring of vital signs, ensuring that users receive timely medical attention when necessary.

## Project Overview

- **Backend**: Built with Django and Django REST Framework, providing a robust API for data management and processing.
- **Frontend**: Developed using React.js, offering a user-friendly interface for both administrators and specialists.
- **Database**: PostgreSQL is used for efficient data storage and retrieval.

## Features

- **24/7 Health Monitoring**: Continuous tracking of vital signs through wearable devices.
- **Real-Time Alerts**: Automated alerts sent to medical specialists based on the urgency of the patient's condition.
- **Role-Based Access**: Different user roles (Admin, SubAdmin, Specialist) with specific permissions and dashboards.
- **Scalable Architecture**: Easily add new specialist roles and functionalities as needed.

## Installation

### Backend

1. Navigate to the `backend` directory.
2. Create a virtual environment and activate it.
3. Install the required packages:
   ```
   pip install -r requirements.txt
   ```
4. Set up the database and run migrations:
   ```
   python manage.py migrate
   ```
5. Start the Django server:
   ```
   python manage.py runserver
   ```

### Frontend

1. Navigate to the `frontend` directory.
2. Install the necessary dependencies:
   ```
   npm install
   ```
3. Start the React application:
   ```
   npm start
   ```

## Usage

- Access the admin portal to manage users and view analytics.
- Specialists can monitor assigned patients and respond to alerts through their dedicated portal.

## Contributing

Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.
