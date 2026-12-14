EASYCART - DJANGO FULL STACK PROJECT

Requirements:
- Python 3.10 or newer
- VS Code
- Internet connection only for installing Django (not needed to run after installation)

SETUP (Windows):
1. Extract this ZIP file.
2. Open VS Code.
3. Click File > Open Folder and select the extracted 'ecommerce_store_vscode' folder.
4. Open Terminal > New Terminal.
5. Create a virtual environment:
   py -m venv venv
6. Activate it:
   venv\Scripts\activate
   If PowerShell blocks activation, run:
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   Then activate again.
7. Install Django:
   py -m pip install -r requirements.txt
8. Create database tables:
   py manage.py makemigrations store
   py manage.py migrate
9. Add sample products:
   py manage.py seed_products
10. Start the website:
    py manage.py runserver
11. Open this address in your browser:
    http://127.0.0.1:8000/

FEATURES:
- Product listing and product detail pages
- Add/remove items from shopping cart (session based)
- User registration, login and logout
- Checkout and order creation
- My Orders page
- SQLite database
- Django admin

OPTIONAL ADMIN:
1. Stop server with Ctrl+C.
2. Run: py manage.py createsuperuser
3. Enter username, email (optional), and password.
4. Start server again: py manage.py runserver
5. Open http://127.0.0.1:8000/admin/

IMPORTANT:
- This is a student/demo project. Checkout creates a sample order; it does not collect real money or use a payment gateway.
- Keep the terminal open while the development server is running.
- To stop the server, press Ctrl+C in the terminal.
