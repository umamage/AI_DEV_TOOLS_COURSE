# TODO Application

This is a simple TODO application built with Django. It allows users to create, edit, delete TODOs, assign due dates, and mark TODOs as resolved.

## Features

- Create TODOs with titles and descriptions
- Assign due dates to TODOs
- Edit existing TODOs
- Delete TODOs
- Mark TODOs as resolved

## Setup Instructions

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd django-todo
   ```

2. **Create a virtual environment:**
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install the required packages:**
   ```
   pip install -r requirements.txt
   ```

4. **Apply migrations:**
   ```
   python manage.py migrate
   ```

5. **Run the development server:**
   ```
   python manage.py runserver
   ```

6. **Access the application:**
   Open your web browser and go to `http://127.0.0.1:8000/`.

## Usage Guidelines

- Use the navigation to create new TODOs or view existing ones.
- You can edit or delete TODOs from the list view.
- Mark TODOs as resolved to keep track of completed tasks.

## License

This project is licensed under the MIT License.