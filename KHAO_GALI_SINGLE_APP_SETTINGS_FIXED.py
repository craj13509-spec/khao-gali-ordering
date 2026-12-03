from flask import Flask, request, jsonify, render_template_string, Response
import os, json, sqlite3, datetime, csv, io, secrets

app = Flask(__name__)
DB = os.environ.get("DB_PATH", "orders.db")
ADMIN_PIN = os.environ.get("ADMIN_PIN", "1234")
MENU = [{"category": "Tandoor Gali Se - Veg Starters", "name": "Paneer Tikka", "price": 360, "veg": True, "description": "", "available": True}, {"category": "Tandoor Gali Se - Veg Starters", "name": "Paneer Malai Tikka", "price": 370, "veg": True, "description": "", "available": True}, {"category": "Tandoor Gali Se - Veg Starters", "name": "Paneer Kali Mirch Tikka", "price": 360, "veg": True, "description": "", "available": True}, {"category": "Tandoor Gali Se - Veg Starters", "name": "Paneer Bhatti Tikka", "price": 370, "veg": True, "description": "", "available": True}, {"category": "Tandoor Gali Se - Veg Starters", "name": "Angari Seekh Kabab", "price": 360, "veg": True, "description": "", "available": True}, {"category": "Tandoor Gali Se - Veg Starters", "name": "Tandoori Mushroom", "price": 360, "veg": True, "description": "", "available": True}, {"category": "Tandoor Gali Se - Veg Starters", "name": "Veg Galouti (Shallow Fry)", "price": 370, "veg": True, "description": "", "available": True}, {"category": "Tandoor Gali Se - Veg Starters", "name": "Soya Tandoori Chaap", "price": 330, "veg": True, "description": "", "available": True}, {"category": "Tandoor Gali Se - Veg Starters", "name": "Soya Malai Chaap", "price": 340, "veg": True, "description": "", "available": True}, {"category": "Tandoor Gali Se - Veg Starters", "name": "Soya Bhatti Chaap", "price": 350, "veg": True, "description": "", "available": True}, {"category": "Tandoor Gali Se - Veg Starters", "name": "Tandoori Broccoli & Pineapple", "price": 350, "veg": True, "description": "", "available": True}, {"category": "Tandoor Gali Se - Veg Starters", "name": "Tandoori Cheese Broccoli", "price": 380, "veg": True, "description": "", "available": True}, {"category": "Veg Roomali Roti Rolls", "name": "Paneer Tikka Roll", "price": 250, "veg": True, "description": "", "available": True}, {"category": "Veg Roomali Roti Rolls", "name": "Paneer Bhatti Tikka Roll", "price": 250, "veg": True, "description": "", "available": True}, {"category": "Veg Roomali Roti Rolls", "name": "Paneer Malai Tikka Roll", "price": 250, "veg": True, "description": "", "available": True}, {"category": "Veg Roomali Roti Rolls", "name": "Soya Bhatti Chaap Roll", "price": 250, "veg": True, "description": "", "available": True}, {"category": "Veg Roomali Roti Rolls", "name": "Soya Malai Chaap Roll", "price": 250, "veg": True, "description": "", "available": True}, {"category": "Veg Roomali Roti Rolls", "name": "Soya Tandoori Chaap Roll", "price": 250, "veg": True, "description": "", "available": True}, {"category": "Veg Roomali Roti Rolls", "name": "Angari Seekh Roll", "price": 250, "veg": True, "description": "", "available": True}, {"category": "Chicken Starters", "name": "Peri Peri Tikka", "price": 440, "veg": False, "description": "", "available": True}, {"category": "Chicken Starters", "name": "Chicken Tikka", "price": 440, "veg": False, "description": "", "available": True}, {"category": "Chicken Starters", "name": "Chicken Lemon Tikka", "price": 450, "veg": False, "description": "", "available": True}, {"category": "Chicken Starters", "name": "Chicken Malai Tikka", "price": 450, "veg": False, "description": "", "available": True}, {"category": "Chicken Starters", "name": "Chicken Kali Mirch Tikka", "price": 440, "veg": False, "description": "", "available": True}, {"category": "Chicken Starters", "name": "Chicken Garlic Tikka", "price": 450, "veg": False, "description": "", "available": True}, {"category": "Chicken Starters", "name": "Chicken Bhatti Tikka", "price": 470, "veg": False, "description": "", "available": True}, {"category": "Chicken Starters", "name": "Chicken Reshmi Tikka", "price": 450, "veg": False, "description": "", "available": True}, {"category": "Chicken Starters", "name": "Tandoori Chicken Full", "price": 620, "veg": False, "description": "", "available": True}, {"category": "Chicken Starters", "name": "Afghani Chicken Full", "price": 640, "veg": False, "description": "", "available": True}, {"category": "Chicken Starters", "name": "Tandoori Bhatti Chicken Full", "price": 650, "veg": False, "description": "", "available": True}, {"category": "Chicken Starters", "name": "Tandoori Chicken Half", "price": 370, "veg": False, "description": "", "available": True}, {"category": "Chicken Starters", "name": "Afghani Chicken Half", "price": 390, "veg": False, "description": "", "available": True}, {"category": "Chicken Starters", "name": "Tandoori Bhatti Chicken Half", "price": 395, "veg": False, "description": "", "available": True}, {"category": "Chicken Starters", "name": "Chicken Tandoori Tangri (4pc)", "price": 420, "veg": False, "description": "", "available": True}, {"category": "Chicken Starters", "name": "Chicken Afghani Tangri (4pc)", "price": 440, "veg": False, "description": "", "available": True}, {"category": "Chicken Starters", "name": "Chicken Bhatti Tangri (4pc)", "price": 450, "veg": False, "description": "", "available": True}, {"category": "Chicken Starters", "name": "Chicken Lemon Tangri (4pc)", "price": 440, "veg": False, "description": "", "available": True}, {"category": "Biryani", "name": "Veg Biryani", "price": 390, "veg": True, "description": "", "available": True}, {"category": "Biryani", "name": "Chicken Biryani", "price": 450, "veg": False, "description": "", "available": True}, {"category": "Chicken Kababs (Chef's Spl.)", "name": "Chicken Seekh Gilafi", "price": 450, "veg": False, "description": "", "available": True}, {"category": "Chicken Kababs (Chef's Spl.)", "name": "Chicken Makhmali Seekh", "price": 430, "veg": False, "description": "", "available": True}, {"category": "Mutton Kababs (Chef's Spl.)", "name": "Mutton Seekh Makhmali (6pc)", "price": 490, "veg": False, "description": "", "available": True}, {"category": "Mutton Kababs (Chef's Spl.)", "name": "Mutton Seekh Kebab (6pc)", "price": 495, "veg": False, "description": "", "available": True}, {"category": "Mutton Kababs (Chef's Spl.)", "name": "Mutton Galauti Kebab (Shallow Fry)", "price": 495, "veg": False, "description": "", "available": True}, {"category": "Fish Tikka / Fish Kabab", "name": "Fish Tikka (Seasonal)", "price": 630, "veg": False, "description": "", "available": True}, {"category": "Fish Tikka / Fish Kabab", "name": "Afghani Fish Tikka (Seasonal)", "price": 650, "veg": False, "description": "", "available": True}, {"category": "Fish Tikka / Fish Kabab", "name": "Fish Lemon Tikka (Seasonal)", "price": 650, "veg": False, "description": "", "available": True}, {"category": "Fish Tikka / Fish Kabab", "name": "Bhatti Fish Tikka (Seasonal)", "price": 680, "veg": False, "description": "", "available": True}, {"category": "Non Veg Roomali Roti Rolls", "name": "Chicken Seekh Roll", "price": 295, "veg": False, "description": "", "available": True}, {"category": "Non Veg Roomali Roti Rolls", "name": "Chicken Makhmali Roll", "price": 295, "veg": False, "description": "", "available": True}, {"category": "Non Veg Roomali Roti Rolls", "name": "Chicken Tikka Roll", "price": 295, "veg": False, "description": "", "available": True}, {"category": "Non Veg Roomali Roti Rolls", "name": "Chicken Malai Tikka Roll", "price": 295, "veg": False, "description": "", "available": True}, {"category": "Non Veg Roomali Roti Rolls", "name": "Chicken Bhatti Tikka Roll", "price": 295, "veg": False, "description": "", "available": True}, {"category": "Non Veg Roomali Roti Rolls", "name": "Mutton Seekh Kebab Roll", "price": 295, "veg": False, "description": "", "available": True}, {"category": "Non Veg Roomali Roti Rolls", "name": "Mutton Makhmali Kebab Roll", "price": 295, "veg": False, "description": "", "available": True}, {"category": "Bread", "name": "Roomali", "price": 30, "veg": True, "description": "", "available": True}, {"category": "Bread", "name": "Khamiri Tandoori Roti", "price": 30, "veg": True, "description": "", "available": True}, {"category": "Bread", "name": "Butter Roti", "price": 40, "veg": True, "description": "", "available": True}, {"category": "Bread", "name": "Plain Naan", "price": 40, "veg": True, "description": "", "available": True}, {"category": "Bread", "name": "Butter Naan", "price": 55, "veg": True, "description": "", "available": True}, {"category": "Bread", "name": "Garlic Naan", "price": 60, "veg": True, "description": "", "available": True}, {"category": "Bread", "name": "Lachha Parantha", "price": 60, "veg": True, "description": "", "available": True}, {"category": "Bread", "name": "Ajwain Parantha", "price": 65, "veg": True, "description": "", "available": True}, {"category": "Bread", "name": "Mint Parantha", "price": 65, "veg": True, "description": "", "available": True}, {"category": "Bread", "name": "Green Chilly Parantha", "price": 65, "veg": True, "description": "", "available": True}, {"category": "Bread", "name": "Red Chilly Parantha", "price": 65, "veg": True, "description": "", "available": True}, {"category": "Chinese Gali Se - Soups", "name": "Thukpa Soup", "price": 250, "veg": True, "description": "", "available": True}, {"category": "Chinese Gali Se - Soups", "name": "Thukpa Soup (Non-Veg)", "price": 270, "veg": False, "description": "", "available": True}, {"category": "Chinese Gali Se - Soups", "name": "Tom Yum Soup", "price": 250, "veg": True, "description": "", "available": True}, {"category": "Chinese Gali Se - Soups", "name": "Tom Yum Soup (Non-Veg)", "price": 270, "veg": False, "description": "", "available": True}, {"category": "Chinese Gali Se - Soups", "name": "Lemon Coriander Soup", "price": 250, "veg": True, "description": "", "available": True}, {"category": "Chinese Gali Se - Soups", "name": "Lemon Coriander Soup (Non-Veg)", "price": 270, "veg": False, "description": "", "available": True}, {"category": "Chinese Gali Se - Soups", "name": "Manchow Soup", "price": 250, "veg": True, "description": "", "available": True}, {"category": "Chinese Gali Se - Soups", "name": "Manchow Soup (Non-Veg)", "price": 270, "veg": False, "description": "", "available": True}, {"category": "Chinese Gali Se - Soups", "name": "Hot & Sour Soup", "price": 250, "veg": True, "description": "", "available": True}, {"category": "Chinese Gali Se - Soups", "name": "Hot & Sour Soup (Non-Veg)", "price": 270, "veg": False, "description": "", "available": True}, {"category": "Chinese Gali Se - Soups", "name": "Sweet Corn Soup", "price": 250, "veg": True, "description": "", "available": True}, {"category": "Chinese Gali Se - Soups", "name": "Sweet Corn Soup (Non-Veg)", "price": 270, "veg": False, "description": "", "available": True}, {"category": "Chinese Veg. Starters", "name": "Honey Chilly Potatoes", "price": 330, "veg": True, "description": "", "available": True}, {"category": "Chinese Veg. Starters", "name": "Crispy Mushroom", "price": 380, "veg": True, "description": "", "available": True}, {"category": "Chinese Veg. Starters", "name": "Chilly Mushroom", "price": 380, "veg": True, "description": "", "available": True}, {"category": "Chinese Veg. Starters", "name": "Chilly Paneer", "price": 380, "veg": True, "description": "", "available": True}, {"category": "Chinese Veg. Starters", "name": "Spring Rolls", "price": 290, "veg": True, "description": "", "available": True}, {"category": "Chinese Veg. Starters", "name": "Stir Fry Veggies", "price": 420, "veg": True, "description": "", "available": True}, {"category": "Chinese Veg. Starters", "name": "Steamed Veggies", "price": 420, "veg": True, "description": "", "available": True}, {"category": "Chinese Veg. Starters", "name": "Crispy Chilly Lotus Stem", "price": 380, "veg": True, "description": "", "available": True}, {"category": "Chinese Veg. Starters", "name": "Manchurian Dry", "price": 380, "veg": True, "description": "", "available": True}, {"category": "Chinese Veg. Starters", "name": "Water Chestnut with Crispy Peppercorn", "price": 450, "veg": True, "description": "", "available": True}, {"category": "Chinese Non-Veg. Starters", "name": "Kung Pao Chicken Dry", "price": 470, "veg": False, "description": "", "available": True}, {"category": "Chinese Non-Veg. Starters", "name": "Chilly Chicken Dry", "price": 460, "veg": False, "description": "", "available": True}, {"category": "Chinese Non-Veg. Starters", "name": "Honey Chilly Chicken Dry", "price": 470, "veg": False, "description": "", "available": True}, {"category": "Chinese Non-Veg. Starters", "name": "Chicken Lollypop (8 Pc)", "price": 420, "veg": False, "description": "", "available": True}, {"category": "Chinese Non-Veg. Starters", "name": "Chicken Wings in Schezwan Style", "price": 470, "veg": False, "description": "", "available": True}, {"category": "Chinese Non-Veg. Starters", "name": "Chicken Black Pepper Dry", "price": 490, "veg": False, "description": "", "available": True}, {"category": "Chinese Non-Veg. Starters", "name": "Chicken Dry Red Chilli", "price": 440, "veg": False, "description": "", "available": True}, {"category": "Chinese Non-Veg. Starters", "name": "Beijing Chicken Dry (Chef's Spl.)", "price": 470, "veg": False, "description": "", "available": True}, {"category": "Chinese Non-Veg. Starters", "name": "Chicken in Black Bean Sauce Dry", "price": 470, "veg": False, "description": "", "available": True}, {"category": "Chinese Non-Veg. Starters", "name": "Basil Chilly Chicken Dry (Chef's Spl.)", "price": 480, "veg": False, "description": "", "available": True}, {"category": "Chinese Non-Veg. Starters", "name": "Chicken Spring Rolls", "price": 330, "veg": False, "description": "", "available": True}, {"category": "Chinese Non-Veg. Starters", "name": "Chicken Manchurian Dry", "price": 470, "veg": False, "description": "", "available": True}, {"category": "Dimsums", "name": "Steamed Dimsums", "price": 270, "veg": True, "description": "", "available": True}, {"category": "Dimsums", "name": "Steamed Dimsums (Non-Veg)", "price": 290, "veg": False, "description": "", "available": True}, {"category": "Dimsums", "name": "Pan Fried Dimsums", "price": 270, "veg": True, "description": "", "available": True}, {"category": "Dimsums", "name": "Pan Fried Dimsums (Non-Veg)", "price": 290, "veg": False, "description": "", "available": True}, {"category": "Dimsums", "name": "Tandoori Dimsums", "price": 290, "veg": True, "description": "", "available": True}, {"category": "Dimsums", "name": "Tandoori Dimsums (Non-Veg)", "price": 310, "veg": False, "description": "", "available": True}, {"category": "Dimsums", "name": "Bhatti Tandoori Dimsums", "price": 300, "veg": True, "description": "", "available": True}, {"category": "Dimsums", "name": "Bhatti Tandoori Dimsums (Non-Veg)", "price": 320, "veg": False, "description": "", "available": True}, {"category": "Dimsums", "name": "Afghani Dimsums", "price": 300, "veg": True, "description": "", "available": True}, {"category": "Dimsums", "name": "Afghani Dimsums (Non-Veg)", "price": 320, "veg": False, "description": "", "available": True}, {"category": "Dimsums", "name": "Jafrani Dimsum", "price": 300, "veg": True, "description": "", "available": True}, {"category": "Dimsums", "name": "Jafrani Dimsum (Non-Veg)", "price": 320, "veg": False, "description": "", "available": True}, {"category": "Dimsums", "name": "Crispy Wontons", "price": 330, "veg": True, "description": "", "available": True}, {"category": "Dimsums", "name": "Crispy Wontons (Non-Veg)", "price": 370, "veg": False, "description": "", "available": True}, {"category": "Chinese Sea Food Starters", "name": "Chilly Fish", "price": 650, "veg": False, "description": "", "available": True}, {"category": "Chinese Sea Food Starters", "name": "Schezwan Fish", "price": 650, "veg": False, "description": "", "available": True}, {"category": "Chinese Sea Food Starters", "name": "Steamed Fish in Ginger Chilly Garlic Soy Sauce (Chef's Spl.)", "price": 670, "veg": False, "description": "", "available": True}, {"category": "Chinese Sea Food Starters", "name": "Fish in Black Bean Sauce (Dry)", "price": 670, "veg": False, "description": "", "available": True}, {"category": "Chinese Sea Food Starters", "name": "Chilly Prawns", "price": 670, "veg": False, "description": "", "available": True}, {"category": "Chinese Sea Food Starters", "name": "Steamed Prawns (Chef's Spl.)", "price": 670, "veg": False, "description": "", "available": True}, {"category": "Chinese Sea Food Starters", "name": "Prawns in Sambal Sauce", "price": 670, "veg": False, "description": "", "available": True}, {"category": "Chinese Main Course Gravies", "name": "Schezwan Sauce", "price": 450, "veg": True, "description": "", "available": True}, {"category": "Chinese Main Course Gravies", "name": "Schezwan Sauce (Non-Veg)", "price": 470, "veg": False, "description": "", "available": True}, {"category": "Chinese Main Course Gravies", "name": "Sambal Sauce (Chef's Spl.)", "price": 450, "veg": True, "description": "", "available": True}, {"category": "Chinese Main Course Gravies", "name": "Sambal Sauce (Chef's Spl.) (Non-Veg)", "price": 470, "veg": False, "description": "", "available": True}, {"category": "Chinese Main Course Gravies", "name": "Thai Green Curry", "price": 480, "veg": True, "description": "", "available": True}, {"category": "Chinese Main Course Gravies", "name": "Thai Green Curry (Non-Veg)", "price": 520, "veg": False, "description": "", "available": True}, {"category": "Chinese Main Course Gravies", "name": "Thai Red Curry", "price": 480, "veg": True, "description": "", "available": True}, {"category": "Chinese Main Course Gravies", "name": "Thai Red Curry (Non-Veg)", "price": 520, "veg": False, "description": "", "available": True}, {"category": "Chinese Main Course Gravies", "name": "Thai Yellow Curry (Chef's Spl.)", "price": 480, "veg": True, "description": "", "available": True}, {"category": "Chinese Main Course Gravies", "name": "Thai Yellow Curry (Chef's Spl.) (Non-Veg)", "price": 520, "veg": False, "description": "", "available": True}, {"category": "Chinese Main Course Gravies", "name": "Black Bean Sauce", "price": 470, "veg": True, "description": "", "available": True}, {"category": "Chinese Main Course Gravies", "name": "Black Bean Sauce (Non-Veg)", "price": 480, "veg": False, "description": "", "available": True}, {"category": "Chinese Main Course Gravies", "name": "Manchurian Gravy", "price": 470, "veg": True, "description": "", "available": True}, {"category": "Chinese Main Course Gravies", "name": "Manchurian Gravy (Non-Veg)", "price": 480, "veg": False, "description": "", "available": True}, {"category": "Chinese Main Course Gravies", "name": "Chilly Paneer Gravy", "price": 450, "veg": True, "description": "", "available": True}, {"category": "Chinese Main Course Gravies", "name": "Black Pepper Sauce", "price": 450, "veg": True, "description": "", "available": True}, {"category": "Chinese Main Course Gravies", "name": "Black Pepper Sauce (Non-Veg)", "price": 480, "veg": False, "description": "", "available": True}, {"category": "Chinese Main Course Gravies", "name": "Chilly Chicken Gravy", "price": 490, "veg": True, "description": "", "available": True}, {"category": "Chinese Main Course Gravies", "name": "Asian Green Oyster", "price": 480, "veg": True, "description": "", "available": True}, {"category": "Chinese Main Course Gravies", "name": "Asian Green Oyster (Non-Veg)", "price": 520, "veg": False, "description": "", "available": True}, {"category": "Indian Main Course Veg", "name": "Dal Makhani", "price": 380, "veg": True, "description": "", "available": True}, {"category": "Indian Main Course Veg", "name": "Shahi Paneer", "price": 410, "veg": True, "description": "", "available": True}, {"category": "Indian Main Course Veg", "name": "Paneer Lababdar", "price": 430, "veg": True, "description": "", "available": True}, {"category": "Indian Main Course Veg", "name": "Kadhai Paneer", "price": 430, "veg": True, "description": "", "available": True}, {"category": "Indian Main Course Veg", "name": "Soya Chapp Masala", "price": 390, "veg": True, "description": "", "available": True}, {"category": "Indian Main Course Veg", "name": "Paneer Butter Masala", "price": 430, "veg": True, "description": "", "available": True}, {"category": "Indian Main Course Veg", "name": "Paneer Tikka Masala", "price": 430, "veg": True, "description": "", "available": True}, {"category": "Indian Main Course Veg", "name": "Dal Tadka", "price": 360, "veg": True, "description": "", "available": True}, {"category": "Indian Main Course Non-Veg", "name": "Butter Chicken Bone (6 Pce)", "price": 490, "veg": False, "description": "", "available": True}, {"category": "Indian Main Course Non-Veg", "name": "Butter Chicken Boneless (10 Pce)", "price": 525, "veg": False, "description": "", "available": True}, {"category": "Indian Main Course Non-Veg", "name": "Chicken Lababdar Bone (6 Pce)", "price": 490, "veg": False, "description": "", "available": True}, {"category": "Indian Main Course Non-Veg", "name": "Chicken Lababdar Boneless (10 Pce)", "price": 525, "veg": False, "description": "", "available": True}, {"category": "Indian Main Course Non-Veg", "name": "Kadhai Chicken Bone (6 Pce)", "price": 490, "veg": False, "description": "", "available": True}, {"category": "Indian Main Course Non-Veg", "name": "Kadhai Chicken Boneless (10 Pce)", "price": 525, "veg": False, "description": "", "available": True}, {"category": "Indian Main Course Non-Veg", "name": "Chicken Tikka Masala Bone (6 Pce)", "price": 490, "veg": False, "description": "", "available": True}, {"category": "Indian Main Course Non-Veg", "name": "Chicken Tikka Masala Boneless (10 Pce)", "price": 525, "veg": False, "description": "", "available": True}, {"category": "Mutton Main Course", "name": "Mutton Roganjosh (4 Pce)", "price": 550, "veg": False, "description": "", "available": True}, {"category": "Mutton Main Course", "name": "Mutton Seekh Masala (10 Pce)", "price": 580, "veg": False, "description": "", "available": True}, {"category": "Add Ons", "name": "Mix Raita", "price": 100, "veg": True, "description": "", "available": True}, {"category": "Add Ons", "name": "Salan", "price": 100, "veg": True, "description": "", "available": True}]

DEFAULT_SETTINGS = {"restaurant_name":"KHAO GALI","subtitle":"Miracle Mile • Sector 60 • Gurugram","logo_url":"","primary":"#0f172a","accent":"#16a34a","currency":"₹","theme":"light","welcome_text":"","font_size":"15","show_descriptions":"1","card_columns":"2"}

def db():
    c=sqlite3.connect(DB); c.row_factory=sqlite3.Row; return c

def init_db():
    c=db()
    c.execute("CREATE TABLE IF NOT EXISTS settings (id INTEGER PRIMARY KEY CHECK(id=1), data TEXT NOT NULL)")
    c.execute("""CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY AUTOINCREMENT, table_no TEXT, customer_name TEXT, phone TEXT,
        items TEXT NOT NULL, total REAL NOT NULL, status TEXT NOT NULL DEFAULT 'NEW',
        created_at TEXT NOT NULL, cancel_token TEXT NOT NULL)""")
    c.execute("""CREATE TABLE IF NOT EXISTS menu_stock (
        item_id TEXT PRIMARY KEY, available INTEGER NOT NULL DEFAULT 1)""")
    cols=[r[1] for r in c.execute("PRAGMA table_info(orders)").fetchall()]
    if "cancel_token" not in cols:
        c.execute("ALTER TABLE orders ADD COLUMN cancel_token TEXT")
        c.execute("UPDATE orders SET cancel_token=? WHERE cancel_token IS NULL OR cancel_token=''", (secrets.token_urlsafe(16),))
    if not c.execute("SELECT 1 FROM settings WHERE id=1").fetchone():
        c.execute("INSERT INTO settings(id,data) VALUES(1,?)",(json.dumps(DEFAULT_SETTINGS),))
    c.commit(); c.close()

def settings():
    c=db(); r=c.execute("SELECT data FROM settings WHERE id=1").fetchone(); c.close()
    return json.loads(r["data"]) if r else DEFAULT_SETTINGS.copy()

def save_settings(data):
    s=settings(); s.update({k:v for k,v in data.items() if k in DEFAULT_SETTINGS})
    c=db(); c.execute("INSERT OR REPLACE INTO settings(id,data) VALUES(1,?)",(json.dumps(s,ensure_ascii=False),)); c.commit(); c.close()
    return s

def item_key(item):
    return str(item.get("id") or item.get("name") or "").strip()

def menu_with_stock():
    c=db()
    rows=c.execute("SELECT item_id,available FROM menu_stock").fetchall()
    c.close()
    stock={r["item_id"]: bool(r["available"]) for r in rows}
    out=[]
    for item in MENU:
        x=dict(item)
        key=item_key(x)
        if key not in stock:
            stock[key]=True
        x["available"]=stock[key]
        out.append(x)
    return out

def set_item_stock(item_id, available):
    c=db()
    c.execute("INSERT OR REPLACE INTO menu_stock(item_id,available) VALUES(?,?)",(str(item_id),1 if available else 0))
    c.commit(); c.close()

def auth(): return request.headers.get("X-Admin-PIN","")==ADMIN_PIN

CUSTOMER = r"""<!doctype html><html lang="hi"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{{s.restaurant_name}}</title>
<style>
:root{--p:{{s.primary}};--a:{{s.accent}}}*{box-sizing:border-box}body{margin:0;font-family:Arial,sans-serif;background:#f5f6f8;color:#111827}
header{position:sticky;top:0;z-index:5;background:var(--p);color:#fff;padding:16px}.wrap{max-width:760px;margin:auto}
.brand{display:flex;gap:12px;align-items:center}.logo{width:48px;height:48px;border-radius:14px;background:#fff;object-fit:cover}
h1{font-size:22px;margin:0}.sub{font-size:12px;opacity:.85;margin-top:4px}.table{background:#fff;margin:12px;border-radius:14px;padding:12px;display:flex;justify-content:space-between}
.search{margin:0 12px 10px;padding:13px;width:calc(100% - 24px);border:1px solid #ddd;border-radius:12px}
.cats{display:flex;overflow:auto;gap:8px;padding:0 12px 10px}.cat{border:0;background:#fff;border-radius:999px;padding:9px 13px;white-space:nowrap}.cat.on{background:var(--a);color:#fff}
.grid{display:grid;grid-template-columns:repeat({{s.card_columns|default("2")}},minmax(0,1fr));gap:10px;padding:0 12px 100px;font-size:{{s.font_size|default("15")}}px}.card{background:#fff;border-radius:16px;overflow:hidden;box-shadow:0 2px 10px #00000010}
.pic{height:135px;background:#e5e7eb;display:flex;align-items:center;justify-content:center;color:#6b7280;font-size:12px}.pic img{width:100%;height:100%;object-fit:cover}
.info{padding:10px}.name{font-weight:700;font-size:15px}.desc{font-size:11px;color:#6b7280;height:31px;overflow:hidden;margin-top:4px}
.row{display:flex;justify-content:space-between;align-items:center;margin-top:9px}.price{font-weight:700}.add{border:0;background:var(--a);color:#fff;border-radius:9px;padding:8px 12px}
.cart{position:fixed;bottom:14px;left:12px;right:12px;max-width:736px;margin:auto;background:var(--a);color:#fff;border:0;border-radius:15px;padding:15px;font-size:16px;font-weight:700;z-index:10}
.modal{display:none;position:fixed;inset:0;background:#0008;z-index:20}.box{position:absolute;bottom:0;left:0;right:0;max-width:760px;margin:auto;background:#fff;border-radius:22px 22px 0 0;padding:18px;max-height:85vh;overflow:auto}
.field{width:100%;padding:12px;border:1px solid #ddd;border-radius:10px;margin:6px 0}.orderbtn{width:100%;padding:14px;background:var(--a);color:#fff;border:0;border-radius:11px;font-weight:700}
.itemline{display:flex;justify-content:space-between;padding:8px 0;border-bottom:1px solid #eee}.empty{text-align:center;padding:40px;color:#777}
@media(min-width:700px){.grid{grid-template-columns:repeat(3,1fr)}}
</style></head><body>
<header><div class="wrap brand">{% if s.logo_url %}<img class="logo" src="{{s.logo_url}}" onerror="this.style.display='none'">{% endif %}
<div><h1>{{s.restaurant_name}}</h1><div class="sub">{{s.subtitle}}</div></div></div></header>
<div class="wrap"><div class="table"><span>Table</span><b id="tableNo">Not selected</b></div>
<input id="search" class="search" placeholder="Search dishes..."><div id="cats" class="cats"></div><div id="grid" class="grid"></div></div>
<button class="cart" onclick="openCart()">🛒 Cart <span id="cartCount">0</span> • ₹<span id="cartTotal">0</span></button>
<div id="modal" class="modal"><div class="box"><div style="display:flex;justify-content:space-between"><h2 style="margin:0">Your Order</h2><button onclick="closeCart()">✕</button></div>
<div id="cartItems"></div><input id="custName" class="field" placeholder="Your name"><input id="phone" class="field" placeholder="Mobile number">
<button class="orderbtn" onclick="placeOrder()">Place Order</button><div id="msg" style="margin-top:10px"></div></div></div>
<script>
const MENU={{menu|safe}};
const s_show_desc={{'true' if s.show_descriptions=='1' else 'false'}};let cart={},table=new URLSearchParams(location.search).get('table')||'',cat='All';
document.getElementById('tableNo').textContent=table?'Table '+table:'Not selected';
const cats=[...new Set(MENU.map(x=>x.category||'Other'))];
document.getElementById('cats').innerHTML=['All',...cats].map(x=>`<button class="cat ${x==='All'?'on':''}" onclick="setCat('${esc(x)}',this)">${esc(x)}</button>`).join('');
function esc(x){return String(x??'').replace(/[&<>"']/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#039;'}[m]))}
function setCat(x,b){cat=x;document.querySelectorAll('.cat').forEach(e=>e.classList.remove('on'));b.classList.add('on');render()}
function render(){let q=document.getElementById('search').value.toLowerCase();let a=MENU.filter(x=>(cat==='All'||x.category===cat)&&((x.name||'').toLowerCase().includes(q)||(x.description||'').toLowerCase().includes(q)));
document.getElementById('grid').innerHTML=a.length?a.map(x=>`<div class="card"><div class="pic">${x.image_url?`<img src="${esc(x.image_url)}" onerror="this.parentElement.innerHTML='No photo'">`:'No photo'}</div><div class="info"><div class="name">${esc(x.name)}</div><div class="desc">${esc(x.description||'')}</div><div class="row"><span class="price">₹${Number(x.price||0).toFixed(0)}</span>${x.available!==false?`<button class="add" onclick="add(${MENU.indexOf(x)})">+ Add</button>`:`<button class="add" disabled style="background:#9ca3af">Out of Stock</button>`}</div></div></div>`).join(''):'<div class="empty">No dishes found</div>'}
function add(i){if(MENU[i].available===false){alert('This item is currently out of stock.');return}cart[i]=(cart[i]||0)+1;update()}function update(){let c=0,t=0;Object.entries(cart).forEach(([i,q])=>{c+=q;t+=q*Number(MENU[i].price||0)});cartCount.textContent=c;cartTotal.textContent=t.toFixed(0)}
function openCart(){modal.style.display='block';drawCart()}function closeCart(){modal.style.display='none'}
function drawCart(){let h='';Object.entries(cart).forEach(([i,q])=>{let x=MENU[i],v=q*Number(x.price||0);h+=`<div class="itemline"><span>${esc(x.name)} × ${q}</span><b>₹${v.toFixed(0)}</b></div>`});cartItems.innerHTML=h||'<div class="empty">Cart empty</div>'}
async function placeOrder(){if(!table){msg.textContent='Please scan the table QR code first.';return}if(!Object.keys(cart).length){msg.textContent='Cart is empty.';return}
let items=Object.entries(cart).map(([i,q])=>({name:MENU[i].name,qty:q,price:Number(MENU[i].price||0)}));let total=items.reduce((s,x)=>s+x.qty*x.price,0);
let r=await fetch('/api/orders',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({table_no:table,customer_name:custName.value,phone:phone.value,items,total})});
let d=await r.json();
if(r.ok){localStorage.setItem('khao_gali_order',JSON.stringify({id:d.id,token:d.cancel_token}));
msg.innerHTML=`<div style="padding:10px;background:#ecfdf5;border-radius:10px"><b>Order #${d.id} placed successfully.</b><br><span id="orderStatus">Status: NEW</span><br><button id="cancelBtn" class="orderbtn" style="margin-top:8px" onclick="cancelMyOrder()">Cancel Order</button></div>`;
cart={};update();drawCart();pollMyOrder()}else{msg.textContent=d.error||'Order could not be placed'}}

async function pollMyOrder(){
let o=JSON.parse(localStorage.getItem('khao_gali_order')||'null'); if(!o)return;
let r=await fetch('/api/orders/'+o.id+'?token='+encodeURIComponent(o.token)); if(!r.ok)return;
let d=await r.json(); let el=document.getElementById('orderStatus'); let cb=document.getElementById('cancelBtn');
if(el)el.textContent='Status: '+d.status;
if(cb)cb.style.display=(d.status==='READY'||d.status==='SERVED'||d.status==='CANCELLED')?'none':'block';
if(d.status!=='READY'&&d.status!=='SERVED'&&d.status!=='CANCELLED')setTimeout(pollMyOrder,5000);
}

async function cancelMyOrder(){
let o=JSON.parse(localStorage.getItem('khao_gali_order')||'null');
if(!o){msg.textContent='No active order found.';return}
if(!confirm('Cancel this order?')) return;
let r=await fetch('/api/orders/'+o.id+'/cancel',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token:o.token})});
let d=await r.json();
msg.textContent=d.message||d.error||'Unable to cancel order';
if(r.ok){localStorage.removeItem('khao_gali_order');let el=document.getElementById('cancelBtn');if(el)el.style.display='none';let st=document.getElementById('orderStatus');if(st)st.textContent='Status: CANCELLED';}}
search.oninput=render;render();
</script></body></html>"""

ADMIN = r"""<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>KHAO GALI Admin</title><style>
*{box-sizing:border-box}body{font-family:Arial,sans-serif;margin:0;background:#f5f6f8;color:#111827}.wrap{max-width:900px;margin:auto;padding:14px}
.top{position:sticky;top:0;z-index:10;background:#0f172a;color:#fff;border-radius:0 0 16px 16px;padding:14px;display:flex;justify-content:space-between;align-items:center;gap:8px}
.top h1{font-size:20px;margin:0}.top button{background:#fff;color:#111827;border:0;padding:10px 13px;border-radius:10px;font-weight:700}
.card{background:#fff;padding:16px;border-radius:15px;margin:12px 0;box-shadow:0 2px 10px #0000000b}.row{display:flex;gap:8px;flex-wrap:wrap}
input,select,button,textarea{font:inherit;padding:10px;border:1px solid #ddd;border-radius:9px}button{cursor:pointer}.green{background:#16a34a;color:#fff;border:0}.red{background:#dc2626;color:#fff;border:0}
.order{border:1px solid #eee;padding:12px;border-radius:12px;margin:8px 0}.small{font-size:12px;color:#666}
.settings{display:none}.setting-grid{display:grid;grid-template-columns:1fr 1fr;gap:10px}.setting-grid input,.setting-grid select,.setting-grid textarea{width:100%}
@media(max-width:600px){.setting-grid{grid-template-columns:1fr}.top{align-items:flex-start}.top h1{font-size:18px}}
.status{font-weight:700}.ok{color:#15803d}.bad{color:#b91c1c}
</style></head><body><div class="wrap">
<div class="top"><h1>⚙️ KHAO GALI Admin</h1><button onclick="toggleSettings()">⚙ Settings</button></div>

<div id="login" class="card"><h2>Admin Login</h2><input id="pin" type="password" placeholder="Admin PIN"><button class="green" onclick="login()">Login</button></div>

<div id="app" style="display:none">
<div id="settingsPanel" class="card settings">
<h2>⚙ Settings</h2>
<div class="setting-grid">
<div><label>Restaurant Name</label><input id="name" placeholder="Restaurant name"></div>
<div><label>Subtitle / Address</label><input id="sub" placeholder="Subtitle"></div>
<div><label>Logo Image URL</label><input id="logo" placeholder="https://..."></div>
<div><label>Primary Color</label><input id="primary" placeholder="#0f172a"></div>
<div><label>Accent / Button Color</label><input id="accent" placeholder="#16a34a"></div>
<div><label>Currency</label><input id="currency" placeholder="₹"></div>
<div><label>Welcome Text</label><input id="welcome" placeholder="Welcome to KHAO GALI"></div>
<div><label>Font Size</label><select id="font_size"><option value="13">Small</option><option value="15">Normal</option><option value="17">Large</option></select></div>
<div><label>Menu Columns</label><select id="card_columns"><option value="1">1 per row</option><option value="2">2 per row</option></select></div>
<div><label>Show Descriptions</label><select id="show_descriptions"><option value="1">Yes</option><option value="0">No</option></select></div>
</div>
<div class="row" style="margin-top:12px"><button class="green" onclick="saveSettings()">Save Settings</button><button onclick="loadSettings()">Reload</button></div>
<p class="small">These settings apply to the customer menu after saving and refreshing the customer page.</p>
</div>

<div class="card"><h2>Live Orders</h2><button onclick="loadOrders()">Refresh</button><div id="orders"></div></div>

<div class="card"><h2>Menu Stock</h2><div id="stockList">Loading...</div></div>

<div class="card"><h2>Daily Report</h2><button onclick="report()">Load</button><pre id="rep"></pre><button onclick="csv()">Download CSV</button></div>
</div></div>

<script>
let PIN='';
function toggleSettings(){if(document.getElementById('app').style.display==='none'){alert('Please login first');return}let p=document.getElementById('settingsPanel');p.style.display=p.style.display==='block'?'none':'block';}
async function login(){PIN=document.getElementById('pin').value.trim();let r=await fetch('/api/settings',{headers:{'X-Admin-PIN':PIN}});if(!r.ok){alert('Wrong PIN');return}document.getElementById('login').style.display='none';document.getElementById('app').style.display='block';await loadSettings();loadOrders();loadStock();}
async function loadSettings(){let r=await fetch('/api/settings',{headers:{'X-Admin-PIN':PIN}});if(!r.ok)return;let s=await r.json();document.getElementById('name').value=s.restaurant_name||'';document.getElementById('sub').value=s.subtitle||'';document.getElementById('logo').value=s.logo_url||'';document.getElementById('primary').value=s.primary||'#0f172a';document.getElementById('accent').value=s.accent||'#16a34a';document.getElementById('currency').value=s.currency||'₹';document.getElementById('welcome').value=s.welcome_text||'';document.getElementById('font_size').value=s.font_size||'15';document.getElementById('card_columns').value=s.card_columns||'2';document.getElementById('show_descriptions').value=s.show_descriptions||'1';}
async function saveSettings(){let payload={restaurant_name:document.getElementById('name').value,subtitle:document.getElementById('sub').value,logo_url:document.getElementById('logo').value,primary:document.getElementById('primary').value,accent:document.getElementById('accent').value,currency:document.getElementById('currency').value,welcome_text:document.getElementById('welcome').value,font_size:document.getElementById('font_size').value,card_columns:document.getElementById('card_columns').value,show_descriptions:document.getElementById('show_descriptions').value};let r=await fetch('/api/settings',{method:'POST',headers:{'Content-Type':'application/json','X-Admin-PIN':PIN},body:JSON.stringify(payload)});if(r.ok){alert('Settings saved successfully');}else{alert('Could not save settings');}}
async function loadOrders(){let r=await fetch('/api/orders',{headers:{'X-Admin-PIN':PIN}});if(!r.ok)return;let a=await r.json();document.getElementById('orders').innerHTML=a.map(o=>`<div class="order"><b>#${o.id} • Table ${o.table_no}</b><div>${o.customer_name||''} ${o.phone||''}</div><div class="small">${o.created_at}</div><div>${o.items.map(x=>`${x.name} × ${x.qty}`).join(', ')}</div><b>₹${o.total}</b><div class="status">Status: ${o.status}</div><div class="row" style="margin-top:8px"><button onclick="status(${o.id},'ACCEPTED')">Accept</button><button onclick="status(${o.id},'PREPARING')">Preparing</button><button onclick="status(${o.id},'READY')">Ready</button><button onclick="status(${o.id},'SERVED')">Served</button><button class="red" onclick="status(${o.id},'CANCELLED')">Cancel</button></div></div>`).join('')||'<div class="small">No orders</div>';}
async function status(id,s){let r=await fetch('/api/orders/'+id,{method:'PATCH',headers:{'Content-Type':'application/json','X-Admin-PIN':PIN},body:JSON.stringify({status:s})});if(!r.ok){alert('Status update failed');return}loadOrders();}
async function loadStock(){let r=await fetch('/api/menu',{headers:{'X-Admin-PIN':PIN}});let a=await r.json();document.getElementById('stockList').innerHTML=a.map(x=>`<div style="display:flex;justify-content:space-between;align-items:center;padding:9px 0;border-bottom:1px solid #eee;gap:8px"><span><b>${x.name}</b><br><span class="small">₹${x.price}</span></span><button onclick="toggleStock('${encodeURIComponent(String(x.id||x.name))}',${x.available!==false})">${x.available!==false?'Mark Out of Stock':'Mark Available'}</button></div>`).join('');}
async function toggleStock(id,currentlyAvailable){await fetch('/api/menu/stock',{method:'POST',headers:{'Content-Type':'application/json','X-Admin-PIN':PIN},body:JSON.stringify({item_id:decodeURIComponent(id),available:!currentlyAvailable})});loadStock();}
async function report(){let r=await fetch('/api/reports/daily',{headers:{'X-Admin-PIN':PIN}});document.getElementById('rep').textContent=JSON.stringify(await r.json(),null,2);}
function csv(){window.location='/api/report.csv?pin='+encodeURIComponent(PIN);}
</script></body></html>"""

@app.route("/")
def home(): return render_template_string(CUSTOMER,s=settings(),menu=json.dumps(menu_with_stock(),ensure_ascii=False))

@app.route("/admin")
def admin(): return render_template_string(ADMIN)

@app.route("/api/settings",methods=["GET","POST"])
def api_settings():
    if not auth(): return jsonify({"error":"Unauthorized"}),401
    return jsonify(save_settings(request.get_json(silent=True) or {})) if request.method=="POST" else jsonify(settings())

@app.route("/api/menu/stock",methods=["POST"])
def api_menu_stock():
    if not auth(): return jsonify({"error":"Unauthorized"}),401
    d=request.get_json(silent=True) or {}
    if not d.get("item_id"): return jsonify({"error":"Missing item_id"}),400
    set_item_stock(d["item_id"], bool(d.get("available")))
    return jsonify({"ok":True})

@app.route("/api/menu")
def api_menu(): return jsonify(menu_with_stock())

@app.route("/api/orders",methods=["GET","POST"])
def api_orders():
    if request.method=="GET":
        if not auth(): return jsonify({"error":"Unauthorized"}),401
        c=db(); rows=c.execute("SELECT * FROM orders ORDER BY id DESC").fetchall(); c.close()
        return jsonify([dict(r,items=json.loads(r["items"])) for r in rows])
    d=request.get_json(silent=True) or {}; items=d.get("items") or []; total=float(d.get("total") or 0)
    if not items or total<=0: return jsonify({"error":"Invalid order"}),400
    stock=menu_with_stock()
    available_names={str(x.get("name")) for x in stock if x.get("available") is not False}
    if any(str(x.get("name")) not in available_names for x in items):
        return jsonify({"error":"One or more selected items are out of stock."}),409
    cancel_token=secrets.token_urlsafe(24)
    c=db(); cur=c.execute("""INSERT INTO orders(table_no,customer_name,phone,items,total,status,created_at,cancel_token)
        VALUES(?,?,?,?,?,'NEW',?,?)""",(str(d.get("table_no","")),str(d.get("customer_name","")),str(d.get("phone","")),
        json.dumps(items,ensure_ascii=False),total,datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),cancel_token))
    oid=cur.lastrowid;c.commit();c.close();return jsonify({"id":oid,"cancel_token":cancel_token,"message":"Order placed successfully"})

@app.route("/api/orders/<int:oid>/cancel",methods=["POST"])
def cancel_order(oid):
    d=request.get_json(silent=True) or {}
    token=str(d.get("token",""))
    admin_ok=auth()
    c=db(); r=c.execute("SELECT status,cancel_token FROM orders WHERE id=?",(oid,)).fetchone()
    if not r:
        c.close(); return jsonify({"error":"Order not found"}),404
    if not admin_ok and token != str(r["cancel_token"] or ""):
        c.close(); return jsonify({"error":"Invalid cancellation token"}),403
    if r["status"] not in ("NEW","ACCEPTED","PREPARING"):
        c.close(); return jsonify({"error":"This order can no longer be cancelled"}),400
    c.execute("UPDATE orders SET status='CANCELLED' WHERE id=?",(oid,)); c.commit(); c.close()
    return jsonify({"message":f"Order #{oid} cancelled successfully"})

@app.route("/api/orders/<int:oid>",methods=["GET","PATCH"])
def one_order(oid):
    token=request.args.get("token","")
    if not auth() and not token: return jsonify({"error":"Unauthorized"}),401
    c=db();r=c.execute("SELECT * FROM orders WHERE id=?",(oid,)).fetchone()
    if token and (not r or str(r["cancel_token"] or "") != str(token)):
        if not auth(): c.close(); return jsonify({"error":"Unauthorized"}),401
    if not r:c.close();return jsonify({"error":"Not found"}),404
    if request.method=="PATCH":
        st=(request.get_json(silent=True) or {}).get("status","NEW");c.execute("UPDATE orders SET status=? WHERE id=?",(st,oid));c.commit()
        r=c.execute("SELECT * FROM orders WHERE id=?",(oid,)).fetchone()
    c.close();d=dict(r);d["items"]=json.loads(d["items"]);return jsonify(d)

@app.route("/api/reports/daily")
def daily_report():
    if not auth(): return jsonify({"error":"Unauthorized"}),401
    today=datetime.date.today().strftime("%Y-%m-%d");c=db();rows=c.execute("SELECT status,total FROM orders WHERE substr(created_at,1,10)=?",(today,)).fetchall();c.close()
    return jsonify({"date":today,"orders":len(rows),"sales":sum(float(r["total"]) for r in rows)})

@app.route("/api/report.csv")
def report_csv():
    if request.args.get("pin")!=ADMIN_PIN:return "Unauthorized",401
    c=db();rows=c.execute("SELECT id,table_no,customer_name,phone,total,status,created_at FROM orders ORDER BY id DESC").fetchall();c.close()
    out=io.StringIO();w=csv.writer(out);w.writerow(["Order ID","Table","Customer","Phone","Total","Status","Created At"])
    for r in rows:w.writerow(list(r))
    return Response(out.getvalue(),mimetype="text/csv",headers={"Content-Disposition":"attachment; filename=khao_gali_orders.csv"})

@app.get("/health")
def health(): return {"status":"ok","menu_items":len(MENU)}

init_db()
if __name__=="__main__": app.run(host="0.0.0.0",port=int(os.environ.get("PORT",5000)))
