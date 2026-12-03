from flask import Flask, request, jsonify, render_template_string
from pathlib import Path
import json, sqlite3, datetime, os

app = Flask(__name__)
BASE = Path(__file__).resolve().parent
DB = BASE / "orders.db"
MENU = [
  {
    "category": "Tandoor Gali Se - Veg Starters",
    "name": "Paneer Tikka",
    "price": 360,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Tandoor Gali Se - Veg Starters",
    "name": "Paneer Malai Tikka",
    "price": 370,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Tandoor Gali Se - Veg Starters",
    "name": "Paneer Kali Mirch Tikka",
    "price": 360,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Tandoor Gali Se - Veg Starters",
    "name": "Paneer Bhatti Tikka",
    "price": 370,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Tandoor Gali Se - Veg Starters",
    "name": "Angari Seekh Kabab",
    "price": 360,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Tandoor Gali Se - Veg Starters",
    "name": "Tandoori Mushroom",
    "price": 360,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Tandoor Gali Se - Veg Starters",
    "name": "Veg Galouti (Shallow Fry)",
    "price": 370,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Tandoor Gali Se - Veg Starters",
    "name": "Soya Tandoori Chaap",
    "price": 330,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Tandoor Gali Se - Veg Starters",
    "name": "Soya Malai Chaap",
    "price": 340,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Tandoor Gali Se - Veg Starters",
    "name": "Soya Bhatti Chaap",
    "price": 350,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Tandoor Gali Se - Veg Starters",
    "name": "Tandoori Broccoli & Pineapple",
    "price": 350,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Tandoor Gali Se - Veg Starters",
    "name": "Tandoori Cheese Broccoli",
    "price": 380,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Veg Roomali Roti Rolls",
    "name": "Paneer Tikka Roll",
    "price": 250,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Veg Roomali Roti Rolls",
    "name": "Paneer Bhatti Tikka Roll",
    "price": 250,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Veg Roomali Roti Rolls",
    "name": "Paneer Malai Tikka Roll",
    "price": 250,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Veg Roomali Roti Rolls",
    "name": "Soya Bhatti Chaap Roll",
    "price": 250,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Veg Roomali Roti Rolls",
    "name": "Soya Malai Chaap Roll",
    "price": 250,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Veg Roomali Roti Rolls",
    "name": "Soya Tandoori Chaap Roll",
    "price": 250,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Veg Roomali Roti Rolls",
    "name": "Angari Seekh Roll",
    "price": 250,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Peri Peri Tikka",
    "price": 440,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Chicken Tikka",
    "price": 440,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Chicken Lemon Tikka",
    "price": 450,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Chicken Malai Tikka",
    "price": 450,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Chicken Kali Mirch Tikka",
    "price": 440,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Chicken Garlic Tikka",
    "price": 450,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Chicken Bhatti Tikka",
    "price": 470,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Chicken Reshmi Tikka",
    "price": 450,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Tandoori Chicken Full",
    "price": 620,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Afghani Chicken Full",
    "price": 640,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Tandoori Bhatti Chicken Full",
    "price": 650,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Tandoori Chicken Half",
    "price": 370,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Afghani Chicken Half",
    "price": 390,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Tandoori Bhatti Chicken Half",
    "price": 395,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Chicken Tandoori Tangri (4pc)",
    "price": 420,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Chicken Afghani Tangri (4pc)",
    "price": 440,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Chicken Bhatti Tangri (4pc)",
    "price": 450,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Chicken Lemon Tangri (4pc)",
    "price": 440,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Biryani",
    "name": "Veg Biryani",
    "price": 390,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Biryani",
    "name": "Chicken Biryani",
    "price": 450,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chicken Kababs (Chef's Spl.)",
    "name": "Chicken Seekh Gilafi",
    "price": 450,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chicken Kababs (Chef's Spl.)",
    "name": "Chicken Makhmali Seekh",
    "price": 430,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Mutton Kababs (Chef's Spl.)",
    "name": "Mutton Seekh Makhmali (6pc)",
    "price": 490,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Mutton Kababs (Chef's Spl.)",
    "name": "Mutton Seekh Kebab (6pc)",
    "price": 495,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Mutton Kababs (Chef's Spl.)",
    "name": "Mutton Galauti Kebab (Shallow Fry)",
    "price": 495,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Fish Tikka / Fish Kabab",
    "name": "Fish Tikka (Seasonal)",
    "price": 630,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Fish Tikka / Fish Kabab",
    "name": "Afghani Fish Tikka (Seasonal)",
    "price": 650,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Fish Tikka / Fish Kabab",
    "name": "Fish Lemon Tikka (Seasonal)",
    "price": 650,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Fish Tikka / Fish Kabab",
    "name": "Bhatti Fish Tikka (Seasonal)",
    "price": 680,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Non Veg Roomali Roti Rolls",
    "name": "Chicken Seekh Roll",
    "price": 295,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Non Veg Roomali Roti Rolls",
    "name": "Chicken Makhmali Roll",
    "price": 295,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Non Veg Roomali Roti Rolls",
    "name": "Chicken Tikka Roll",
    "price": 295,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Non Veg Roomali Roti Rolls",
    "name": "Chicken Malai Tikka Roll",
    "price": 295,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Non Veg Roomali Roti Rolls",
    "name": "Chicken Bhatti Tikka Roll",
    "price": 295,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Non Veg Roomali Roti Rolls",
    "name": "Mutton Seekh Kebab Roll",
    "price": 295,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Non Veg Roomali Roti Rolls",
    "name": "Mutton Makhmali Kebab Roll",
    "price": 295,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Bread",
    "name": "Roomali",
    "price": 30,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Bread",
    "name": "Khamiri Tandoori Roti",
    "price": 30,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Bread",
    "name": "Butter Roti",
    "price": 40,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Bread",
    "name": "Plain Naan",
    "price": 40,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Bread",
    "name": "Butter Naan",
    "price": 55,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Bread",
    "name": "Garlic Naan",
    "price": 60,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Bread",
    "name": "Lachha Parantha",
    "price": 60,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Bread",
    "name": "Ajwain Parantha",
    "price": 65,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Bread",
    "name": "Mint Parantha",
    "price": 65,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Bread",
    "name": "Green Chilly Parantha",
    "price": 65,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Bread",
    "name": "Red Chilly Parantha",
    "price": 65,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Gali Se - Soups",
    "name": "Thukpa Soup",
    "price": 250,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Gali Se - Soups",
    "name": "Thukpa Soup (Non-Veg)",
    "price": 270,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Gali Se - Soups",
    "name": "Tom Yum Soup",
    "price": 250,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Gali Se - Soups",
    "name": "Tom Yum Soup (Non-Veg)",
    "price": 270,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Gali Se - Soups",
    "name": "Lemon Coriander Soup",
    "price": 250,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Gali Se - Soups",
    "name": "Lemon Coriander Soup (Non-Veg)",
    "price": 270,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Gali Se - Soups",
    "name": "Manchow Soup",
    "price": 250,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Gali Se - Soups",
    "name": "Manchow Soup (Non-Veg)",
    "price": 270,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Gali Se - Soups",
    "name": "Hot & Sour Soup",
    "price": 250,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Gali Se - Soups",
    "name": "Hot & Sour Soup (Non-Veg)",
    "price": 270,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Gali Se - Soups",
    "name": "Sweet Corn Soup",
    "price": 250,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Gali Se - Soups",
    "name": "Sweet Corn Soup (Non-Veg)",
    "price": 270,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Veg. Starters",
    "name": "Honey Chilly Potatoes",
    "price": 330,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Veg. Starters",
    "name": "Crispy Mushroom",
    "price": 380,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Veg. Starters",
    "name": "Chilly Mushroom",
    "price": 380,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Veg. Starters",
    "name": "Chilly Paneer",
    "price": 380,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Veg. Starters",
    "name": "Spring Rolls",
    "price": 290,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Veg. Starters",
    "name": "Stir Fry Veggies",
    "price": 420,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Veg. Starters",
    "name": "Steamed Veggies",
    "price": 420,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Veg. Starters",
    "name": "Crispy Chilly Lotus Stem",
    "price": 380,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Veg. Starters",
    "name": "Manchurian Dry",
    "price": 380,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Veg. Starters",
    "name": "Water Chestnut with Crispy Peppercorn",
    "price": 450,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Non-Veg. Starters",
    "name": "Kung Pao Chicken Dry",
    "price": 470,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Non-Veg. Starters",
    "name": "Chilly Chicken Dry",
    "price": 460,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Non-Veg. Starters",
    "name": "Honey Chilly Chicken Dry",
    "price": 470,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Non-Veg. Starters",
    "name": "Chicken Lollypop (8 Pc)",
    "price": 420,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Non-Veg. Starters",
    "name": "Chicken Wings in Schezwan Style",
    "price": 470,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Non-Veg. Starters",
    "name": "Chicken Black Pepper Dry",
    "price": 490,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Non-Veg. Starters",
    "name": "Chicken Dry Red Chilli",
    "price": 440,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Non-Veg. Starters",
    "name": "Beijing Chicken Dry (Chef's Spl.)",
    "price": 470,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Non-Veg. Starters",
    "name": "Chicken in Black Bean Sauce Dry",
    "price": 470,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Non-Veg. Starters",
    "name": "Basil Chilly Chicken Dry (Chef's Spl.)",
    "price": 480,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Non-Veg. Starters",
    "name": "Chicken Spring Rolls",
    "price": 330,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Non-Veg. Starters",
    "name": "Chicken Manchurian Dry",
    "price": 470,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Dimsums",
    "name": "Steamed Dimsums",
    "price": 270,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Dimsums",
    "name": "Steamed Dimsums (Non-Veg)",
    "price": 290,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Dimsums",
    "name": "Pan Fried Dimsums",
    "price": 270,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Dimsums",
    "name": "Pan Fried Dimsums (Non-Veg)",
    "price": 290,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Dimsums",
    "name": "Tandoori Dimsums",
    "price": 290,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Dimsums",
    "name": "Tandoori Dimsums (Non-Veg)",
    "price": 310,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Dimsums",
    "name": "Bhatti Tandoori Dimsums",
    "price": 300,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Dimsums",
    "name": "Bhatti Tandoori Dimsums (Non-Veg)",
    "price": 320,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Dimsums",
    "name": "Afghani Dimsums",
    "price": 300,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Dimsums",
    "name": "Afghani Dimsums (Non-Veg)",
    "price": 320,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Dimsums",
    "name": "Jafrani Dimsum",
    "price": 300,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Dimsums",
    "name": "Jafrani Dimsum (Non-Veg)",
    "price": 320,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Dimsums",
    "name": "Crispy Wontons",
    "price": 330,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Dimsums",
    "name": "Crispy Wontons (Non-Veg)",
    "price": 370,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Sea Food Starters",
    "name": "Chilly Fish",
    "price": 650,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Sea Food Starters",
    "name": "Schezwan Fish",
    "price": 650,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Sea Food Starters",
    "name": "Steamed Fish in Ginger Chilly Garlic Soy Sauce (Chef's Spl.)",
    "price": 670,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Sea Food Starters",
    "name": "Fish in Black Bean Sauce (Dry)",
    "price": 670,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Sea Food Starters",
    "name": "Chilly Prawns",
    "price": 670,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Sea Food Starters",
    "name": "Steamed Prawns (Chef's Spl.)",
    "price": 670,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Sea Food Starters",
    "name": "Prawns in Sambal Sauce",
    "price": 670,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Main Course Gravies",
    "name": "Schezwan Sauce",
    "price": 450,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Main Course Gravies",
    "name": "Schezwan Sauce (Non-Veg)",
    "price": 470,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Main Course Gravies",
    "name": "Sambal Sauce (Chef's Spl.)",
    "price": 450,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Main Course Gravies",
    "name": "Sambal Sauce (Chef's Spl.) (Non-Veg)",
    "price": 470,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Main Course Gravies",
    "name": "Thai Green Curry",
    "price": 480,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Main Course Gravies",
    "name": "Thai Green Curry (Non-Veg)",
    "price": 520,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Main Course Gravies",
    "name": "Thai Red Curry",
    "price": 480,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Main Course Gravies",
    "name": "Thai Red Curry (Non-Veg)",
    "price": 520,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Main Course Gravies",
    "name": "Thai Yellow Curry (Chef's Spl.)",
    "price": 480,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Main Course Gravies",
    "name": "Thai Yellow Curry (Chef's Spl.) (Non-Veg)",
    "price": 520,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Main Course Gravies",
    "name": "Black Bean Sauce",
    "price": 470,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Main Course Gravies",
    "name": "Black Bean Sauce (Non-Veg)",
    "price": 480,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Main Course Gravies",
    "name": "Manchurian Gravy",
    "price": 470,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Main Course Gravies",
    "name": "Manchurian Gravy (Non-Veg)",
    "price": 480,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Main Course Gravies",
    "name": "Chilly Paneer Gravy",
    "price": 450,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Main Course Gravies",
    "name": "Black Pepper Sauce",
    "price": 450,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Main Course Gravies",
    "name": "Black Pepper Sauce (Non-Veg)",
    "price": 480,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Main Course Gravies",
    "name": "Chilly Chicken Gravy",
    "price": 490,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Main Course Gravies",
    "name": "Asian Green Oyster",
    "price": 480,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Chinese Main Course Gravies",
    "name": "Asian Green Oyster (Non-Veg)",
    "price": 520,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Indian Main Course Veg",
    "name": "Dal Makhani",
    "price": 380,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Indian Main Course Veg",
    "name": "Shahi Paneer",
    "price": 410,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Indian Main Course Veg",
    "name": "Paneer Lababdar",
    "price": 430,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Indian Main Course Veg",
    "name": "Kadhai Paneer",
    "price": 430,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Indian Main Course Veg",
    "name": "Soya Chapp Masala",
    "price": 390,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Indian Main Course Veg",
    "name": "Paneer Butter Masala",
    "price": 430,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Indian Main Course Veg",
    "name": "Paneer Tikka Masala",
    "price": 430,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Indian Main Course Veg",
    "name": "Dal Tadka",
    "price": 360,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Indian Main Course Non-Veg",
    "name": "Butter Chicken Bone (6 Pce)",
    "price": 490,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Indian Main Course Non-Veg",
    "name": "Butter Chicken Boneless (10 Pce)",
    "price": 525,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Indian Main Course Non-Veg",
    "name": "Chicken Lababdar Bone (6 Pce)",
    "price": 490,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Indian Main Course Non-Veg",
    "name": "Chicken Lababdar Boneless (10 Pce)",
    "price": 525,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Indian Main Course Non-Veg",
    "name": "Kadhai Chicken Bone (6 Pce)",
    "price": 490,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Indian Main Course Non-Veg",
    "name": "Kadhai Chicken Boneless (10 Pce)",
    "price": 525,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Indian Main Course Non-Veg",
    "name": "Chicken Tikka Masala Bone (6 Pce)",
    "price": 490,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Indian Main Course Non-Veg",
    "name": "Chicken Tikka Masala Boneless (10 Pce)",
    "price": 525,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Mutton Main Course",
    "name": "Mutton Roganjosh (4 Pce)",
    "price": 550,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Mutton Main Course",
    "name": "Mutton Seekh Masala (10 Pce)",
    "price": 580,
    "veg": False,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Add Ons",
    "name": "Mix Raita",
    "price": 100,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  },
  {
    "category": "Add Ons",
    "name": "Salan",
    "price": 100,
    "veg": True,
    "description": "",
    "available": True,
    "image": ""
  }
]

HTML = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>KHAO GALI</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:Arial,Helvetica,sans-serif;background:#f7f1e5;color:#111;padding-bottom:92px}
header{position:sticky;top:0;z-index:10;background:#005b46;color:#fff;padding:18px 20px 16px;box-shadow:0 2px 8px #0002}
.brand{font-size:30px;font-weight:900;letter-spacing:.5px}.sub{font-size:14px;margin-top:5px;opacity:.95}.table{display:flex;align-items:center;justify-content:space-between;margin-top:14px;font-size:20px;font-weight:800}
.table button{background:#fff;color:#005b46;border:0;border-radius:35px;padding:13px 28px;font-size:16px;font-weight:700}
.wrap{padding:14px 18px}.search{width:100%;border:0;border-radius:32px;padding:17px 20px;font-size:19px;outline:none;background:#fff;margin-bottom:12px}
.cats{display:flex;gap:8px;overflow:auto;padding:3px 0 12px;scrollbar-width:none}.cats::-webkit-scrollbar{display:none}.cat{white-space:nowrap;border:0;border-radius:28px;padding:12px 18px;background:#fff;font-size:15px}.cat.active{background:#005b46;color:#fff}
.section{font-size:24px;font-weight:900;margin:14px 0 10px}.card{background:#fff;border-radius:22px;margin:10px 0;padding:12px;display:flex;gap:12px;align-items:center;box-shadow:0 1px 5px #0001;cursor:pointer}
.photo{width:112px;height:112px;border-radius:16px;object-fit:cover;background:#eee;flex:0 0 112px}.info{min-width:0;flex:1}.name{font-size:19px;font-weight:800;line-height:1.15}.desc{font-size:13px;color:#666;margin-top:6px;line-height:1.3}.price{font-size:19px;font-weight:900;color:#005b46;margin-top:7px}
.add{border:0;background:#005b46;color:#fff;border-radius:28px;padding:13px 20px;font-size:15px;font-weight:800;min-width:76px}
.bottom{position:fixed;left:18px;right:18px;bottom:14px;z-index:20;background:#005b46;color:#fff;border-radius:32px;padding:15px 20px;display:flex;justify-content:space-between;align-items:center;box-shadow:0 5px 20px #0004;font-weight:800}
.modal{display:none;position:fixed;inset:0;background:#0008;z-index:50;align-items:flex-end}.modal.show{display:flex}.sheet{background:#fff;width:100%;max-height:88vh;overflow:auto;border-radius:26px 26px 0 0;padding:20px}.sheet img{width:100%;max-height:300px;object-fit:cover;border-radius:18px;background:#eee}.close{float:right;border:0;background:#eee;border-radius:50%;width:40px;height:40px;font-size:22px}.qty{display:flex;gap:12px;align-items:center;margin:18px 0}.qty button{width:42px;height:42px;border:0;border-radius:50%;background:#005b46;color:#fff;font-size:22px}
.empty{padding:35px;text-align:center;color:#666}@media(min-width:700px){.wrap{max-width:900px;margin:auto}.bottom{max-width:864px;margin:auto}}
</style></head><body>
<header><div class="brand">KHAO GALI</div><div class="sub">G24 • MIRACLE MILE • SECTOR 60 • GURUGRAM</div><div class="table"><span id="tableText">TABLE NOT SELECTED</span><button onclick="changeTable()">CHANGE</button></div></header>
<div class="wrap"><input id="search" class="search" placeholder="Search your favourite dish" oninput="render()"><div id="cats" class="cats"></div><main id="menu"></main></div>
<div class="bottom" onclick="openCart()"><span>VIEW CART</span><span id="count">0</span></div>
<div id="modal" class="modal" onclick="if(event.target===this)closeModal()"><div class="sheet"><button class="close" onclick="closeModal()">×</button><div id="details"></div></div></div>
<div id="cartModal" class="modal" onclick="if(event.target===this)closeCart()"><div class="sheet"><button class="close" onclick="closeCart()">×</button><h2>Your Order</h2><div id="cart"></div><h3 id="total"></h3><button class="add" style="width:100%;padding:16px" onclick="placeOrder()">PLACE ORDER</button></div></div>
<script>
const MENU=[{"category": "Tandoor Gali Se - Veg Starters", "name": "Paneer Tikka", "price": 360, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Tandoor Gali Se - Veg Starters", "name": "Paneer Malai Tikka", "price": 370, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Tandoor Gali Se - Veg Starters", "name": "Paneer Kali Mirch Tikka", "price": 360, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Tandoor Gali Se - Veg Starters", "name": "Paneer Bhatti Tikka", "price": 370, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Tandoor Gali Se - Veg Starters", "name": "Angari Seekh Kabab", "price": 360, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Tandoor Gali Se - Veg Starters", "name": "Tandoori Mushroom", "price": 360, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Tandoor Gali Se - Veg Starters", "name": "Veg Galouti (Shallow Fry)", "price": 370, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Tandoor Gali Se - Veg Starters", "name": "Soya Tandoori Chaap", "price": 330, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Tandoor Gali Se - Veg Starters", "name": "Soya Malai Chaap", "price": 340, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Tandoor Gali Se - Veg Starters", "name": "Soya Bhatti Chaap", "price": 350, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Tandoor Gali Se - Veg Starters", "name": "Tandoori Broccoli & Pineapple", "price": 350, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Tandoor Gali Se - Veg Starters", "name": "Tandoori Cheese Broccoli", "price": 380, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Veg Roomali Roti Rolls", "name": "Paneer Tikka Roll", "price": 250, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Veg Roomali Roti Rolls", "name": "Paneer Bhatti Tikka Roll", "price": 250, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Veg Roomali Roti Rolls", "name": "Paneer Malai Tikka Roll", "price": 250, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Veg Roomali Roti Rolls", "name": "Soya Bhatti Chaap Roll", "price": 250, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Veg Roomali Roti Rolls", "name": "Soya Malai Chaap Roll", "price": 250, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Veg Roomali Roti Rolls", "name": "Soya Tandoori Chaap Roll", "price": 250, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Veg Roomali Roti Rolls", "name": "Angari Seekh Roll", "price": 250, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Chicken Starters", "name": "Peri Peri Tikka", "price": 440, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chicken Starters", "name": "Chicken Tikka", "price": 440, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chicken Starters", "name": "Chicken Lemon Tikka", "price": 450, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chicken Starters", "name": "Chicken Malai Tikka", "price": 450, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chicken Starters", "name": "Chicken Kali Mirch Tikka", "price": 440, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chicken Starters", "name": "Chicken Garlic Tikka", "price": 450, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chicken Starters", "name": "Chicken Bhatti Tikka", "price": 470, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chicken Starters", "name": "Chicken Reshmi Tikka", "price": 450, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chicken Starters", "name": "Tandoori Chicken Full", "price": 620, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chicken Starters", "name": "Afghani Chicken Full", "price": 640, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chicken Starters", "name": "Tandoori Bhatti Chicken Full", "price": 650, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chicken Starters", "name": "Tandoori Chicken Half", "price": 370, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chicken Starters", "name": "Afghani Chicken Half", "price": 390, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chicken Starters", "name": "Tandoori Bhatti Chicken Half", "price": 395, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chicken Starters", "name": "Chicken Tandoori Tangri (4pc)", "price": 420, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chicken Starters", "name": "Chicken Afghani Tangri (4pc)", "price": 440, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chicken Starters", "name": "Chicken Bhatti Tangri (4pc)", "price": 450, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chicken Starters", "name": "Chicken Lemon Tangri (4pc)", "price": 440, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Biryani", "name": "Veg Biryani", "price": 390, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Biryani", "name": "Chicken Biryani", "price": 450, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chicken Kababs (Chef's Spl.)", "name": "Chicken Seekh Gilafi", "price": 450, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chicken Kababs (Chef's Spl.)", "name": "Chicken Makhmali Seekh", "price": 430, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Mutton Kababs (Chef's Spl.)", "name": "Mutton Seekh Makhmali (6pc)", "price": 490, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Mutton Kababs (Chef's Spl.)", "name": "Mutton Seekh Kebab (6pc)", "price": 495, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Mutton Kababs (Chef's Spl.)", "name": "Mutton Galauti Kebab (Shallow Fry)", "price": 495, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Fish Tikka / Fish Kabab", "name": "Fish Tikka (Seasonal)", "price": 630, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Fish Tikka / Fish Kabab", "name": "Afghani Fish Tikka (Seasonal)", "price": 650, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Fish Tikka / Fish Kabab", "name": "Fish Lemon Tikka (Seasonal)", "price": 650, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Fish Tikka / Fish Kabab", "name": "Bhatti Fish Tikka (Seasonal)", "price": 680, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Non Veg Roomali Roti Rolls", "name": "Chicken Seekh Roll", "price": 295, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Non Veg Roomali Roti Rolls", "name": "Chicken Makhmali Roll", "price": 295, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Non Veg Roomali Roti Rolls", "name": "Chicken Tikka Roll", "price": 295, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Non Veg Roomali Roti Rolls", "name": "Chicken Malai Tikka Roll", "price": 295, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Non Veg Roomali Roti Rolls", "name": "Chicken Bhatti Tikka Roll", "price": 295, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Non Veg Roomali Roti Rolls", "name": "Mutton Seekh Kebab Roll", "price": 295, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Non Veg Roomali Roti Rolls", "name": "Mutton Makhmali Kebab Roll", "price": 295, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Bread", "name": "Roomali", "price": 30, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Bread", "name": "Khamiri Tandoori Roti", "price": 30, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Bread", "name": "Butter Roti", "price": 40, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Bread", "name": "Plain Naan", "price": 40, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Bread", "name": "Butter Naan", "price": 55, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Bread", "name": "Garlic Naan", "price": 60, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Bread", "name": "Lachha Parantha", "price": 60, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Bread", "name": "Ajwain Parantha", "price": 65, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Bread", "name": "Mint Parantha", "price": 65, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Bread", "name": "Green Chilly Parantha", "price": 65, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Bread", "name": "Red Chilly Parantha", "price": 65, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Chinese Gali Se - Soups", "name": "Thukpa Soup", "price": 250, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Chinese Gali Se - Soups", "name": "Thukpa Soup (Non-Veg)", "price": 270, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Gali Se - Soups", "name": "Tom Yum Soup", "price": 250, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Chinese Gali Se - Soups", "name": "Tom Yum Soup (Non-Veg)", "price": 270, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Gali Se - Soups", "name": "Lemon Coriander Soup", "price": 250, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Chinese Gali Se - Soups", "name": "Lemon Coriander Soup (Non-Veg)", "price": 270, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Gali Se - Soups", "name": "Manchow Soup", "price": 250, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Chinese Gali Se - Soups", "name": "Manchow Soup (Non-Veg)", "price": 270, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Gali Se - Soups", "name": "Hot & Sour Soup", "price": 250, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Chinese Gali Se - Soups", "name": "Hot & Sour Soup (Non-Veg)", "price": 270, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Gali Se - Soups", "name": "Sweet Corn Soup", "price": 250, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Chinese Gali Se - Soups", "name": "Sweet Corn Soup (Non-Veg)", "price": 270, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Veg. Starters", "name": "Honey Chilly Potatoes", "price": 330, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Chinese Veg. Starters", "name": "Crispy Mushroom", "price": 380, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Chinese Veg. Starters", "name": "Chilly Mushroom", "price": 380, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Chinese Veg. Starters", "name": "Chilly Paneer", "price": 380, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Chinese Veg. Starters", "name": "Spring Rolls", "price": 290, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Chinese Veg. Starters", "name": "Stir Fry Veggies", "price": 420, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Chinese Veg. Starters", "name": "Steamed Veggies", "price": 420, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Chinese Veg. Starters", "name": "Crispy Chilly Lotus Stem", "price": 380, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Chinese Veg. Starters", "name": "Manchurian Dry", "price": 380, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Chinese Veg. Starters", "name": "Water Chestnut with Crispy Peppercorn", "price": 450, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Chinese Non-Veg. Starters", "name": "Kung Pao Chicken Dry", "price": 470, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Non-Veg. Starters", "name": "Chilly Chicken Dry", "price": 460, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Non-Veg. Starters", "name": "Honey Chilly Chicken Dry", "price": 470, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Non-Veg. Starters", "name": "Chicken Lollypop (8 Pc)", "price": 420, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Non-Veg. Starters", "name": "Chicken Wings in Schezwan Style", "price": 470, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Non-Veg. Starters", "name": "Chicken Black Pepper Dry", "price": 490, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Non-Veg. Starters", "name": "Chicken Dry Red Chilli", "price": 440, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Non-Veg. Starters", "name": "Beijing Chicken Dry (Chef's Spl.)", "price": 470, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Non-Veg. Starters", "name": "Chicken in Black Bean Sauce Dry", "price": 470, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Non-Veg. Starters", "name": "Basil Chilly Chicken Dry (Chef's Spl.)", "price": 480, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Non-Veg. Starters", "name": "Chicken Spring Rolls", "price": 330, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Non-Veg. Starters", "name": "Chicken Manchurian Dry", "price": 470, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Dimsums", "name": "Steamed Dimsums", "price": 270, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Dimsums", "name": "Steamed Dimsums (Non-Veg)", "price": 290, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Dimsums", "name": "Pan Fried Dimsums", "price": 270, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Dimsums", "name": "Pan Fried Dimsums (Non-Veg)", "price": 290, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Dimsums", "name": "Tandoori Dimsums", "price": 290, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Dimsums", "name": "Tandoori Dimsums (Non-Veg)", "price": 310, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Dimsums", "name": "Bhatti Tandoori Dimsums", "price": 300, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Dimsums", "name": "Bhatti Tandoori Dimsums (Non-Veg)", "price": 320, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Dimsums", "name": "Afghani Dimsums", "price": 300, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Dimsums", "name": "Afghani Dimsums (Non-Veg)", "price": 320, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Dimsums", "name": "Jafrani Dimsum", "price": 300, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Dimsums", "name": "Jafrani Dimsum (Non-Veg)", "price": 320, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Dimsums", "name": "Crispy Wontons", "price": 330, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Dimsums", "name": "Crispy Wontons (Non-Veg)", "price": 370, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Sea Food Starters", "name": "Chilly Fish", "price": 650, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Sea Food Starters", "name": "Schezwan Fish", "price": 650, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Sea Food Starters", "name": "Steamed Fish in Ginger Chilly Garlic Soy Sauce (Chef's Spl.)", "price": 670, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Sea Food Starters", "name": "Fish in Black Bean Sauce (Dry)", "price": 670, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Sea Food Starters", "name": "Chilly Prawns", "price": 670, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Sea Food Starters", "name": "Steamed Prawns (Chef's Spl.)", "price": 670, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Sea Food Starters", "name": "Prawns in Sambal Sauce", "price": 670, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Main Course Gravies", "name": "Schezwan Sauce", "price": 450, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Chinese Main Course Gravies", "name": "Schezwan Sauce (Non-Veg)", "price": 470, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Main Course Gravies", "name": "Sambal Sauce (Chef's Spl.)", "price": 450, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Chinese Main Course Gravies", "name": "Sambal Sauce (Chef's Spl.) (Non-Veg)", "price": 470, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Main Course Gravies", "name": "Thai Green Curry", "price": 480, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Chinese Main Course Gravies", "name": "Thai Green Curry (Non-Veg)", "price": 520, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Main Course Gravies", "name": "Thai Red Curry", "price": 480, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Chinese Main Course Gravies", "name": "Thai Red Curry (Non-Veg)", "price": 520, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Main Course Gravies", "name": "Thai Yellow Curry (Chef's Spl.)", "price": 480, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Chinese Main Course Gravies", "name": "Thai Yellow Curry (Chef's Spl.) (Non-Veg)", "price": 520, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Main Course Gravies", "name": "Black Bean Sauce", "price": 470, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Chinese Main Course Gravies", "name": "Black Bean Sauce (Non-Veg)", "price": 480, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Main Course Gravies", "name": "Manchurian Gravy", "price": 470, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Chinese Main Course Gravies", "name": "Manchurian Gravy (Non-Veg)", "price": 480, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Main Course Gravies", "name": "Chilly Paneer Gravy", "price": 450, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Chinese Main Course Gravies", "name": "Black Pepper Sauce", "price": 450, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Chinese Main Course Gravies", "name": "Black Pepper Sauce (Non-Veg)", "price": 480, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Chinese Main Course Gravies", "name": "Chilly Chicken Gravy", "price": 490, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Chinese Main Course Gravies", "name": "Asian Green Oyster", "price": 480, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Chinese Main Course Gravies", "name": "Asian Green Oyster (Non-Veg)", "price": 520, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Indian Main Course Veg", "name": "Dal Makhani", "price": 380, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Indian Main Course Veg", "name": "Shahi Paneer", "price": 410, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Indian Main Course Veg", "name": "Paneer Lababdar", "price": 430, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Indian Main Course Veg", "name": "Kadhai Paneer", "price": 430, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Indian Main Course Veg", "name": "Soya Chapp Masala", "price": 390, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Indian Main Course Veg", "name": "Paneer Butter Masala", "price": 430, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Indian Main Course Veg", "name": "Paneer Tikka Masala", "price": 430, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Indian Main Course Veg", "name": "Dal Tadka", "price": 360, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Indian Main Course Non-Veg", "name": "Butter Chicken Bone (6 Pce)", "price": 490, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Indian Main Course Non-Veg", "name": "Butter Chicken Boneless (10 Pce)", "price": 525, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Indian Main Course Non-Veg", "name": "Chicken Lababdar Bone (6 Pce)", "price": 490, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Indian Main Course Non-Veg", "name": "Chicken Lababdar Boneless (10 Pce)", "price": 525, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Indian Main Course Non-Veg", "name": "Kadhai Chicken Bone (6 Pce)", "price": 490, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Indian Main Course Non-Veg", "name": "Kadhai Chicken Boneless (10 Pce)", "price": 525, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Indian Main Course Non-Veg", "name": "Chicken Tikka Masala Bone (6 Pce)", "price": 490, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Indian Main Course Non-Veg", "name": "Chicken Tikka Masala Boneless (10 Pce)", "price": 525, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Mutton Main Course", "name": "Mutton Roganjosh (4 Pce)", "price": 550, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Mutton Main Course", "name": "Mutton Seekh Masala (10 Pce)", "price": 580, "veg": False, "description": "", "available": True, "image": ""}, {"category": "Add Ons", "name": "Mix Raita", "price": 100, "veg": True, "description": "", "available": True, "image": ""}, {"category": "Add Ons", "name": "Salan", "price": 100, "veg": True, "description": "", "available": True, "image": ""}];
let table=new URLSearchParams(location.search).get('table')||''; let cart=[]; let active='ALL';
const money=n=>'₹'+Number(n).toLocaleString('en-IN');
function esc(s){return String(s||'').replace(/[&<>'"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;',"'":'&#39;','"':'&quot;'}[c]))}
function imgFor(x){return x.image||''}
function changeTable(){const t=prompt('Enter table number (01-14)',table||'01');if(t){table=String(t).padStart(2,'0');history.replaceState(null,'','?table='+table);document.getElementById('tableText').textContent='TABLE '+table;}}
function renderCats(){const cats=['ALL',...new Set(MENU.filter(x=>x.available!==false).map(x=>x.category))];document.getElementById('cats').innerHTML=cats.map(c=>`<button class="cat ${c===active?'active':''}" onclick="active='${esc(c)}';render()">${esc(c)}</button>`).join('')}
function render(){renderCats();const q=document.getElementById('search').value.toLowerCase();const arr=MENU.filter(x=>x.available!==false&&(active==='ALL'||x.category===active)&&(x.name+' '+x.category).toLowerCase().includes(q));if(!arr.length){document.getElementById('menu').innerHTML='<div class="empty">No dishes found.</div>';return};let groups={};arr.forEach(x=>(groups[x.category]??=[]).push(x));document.getElementById('menu').innerHTML=Object.entries(groups).map(([cat,items])=>`<section><div class="section">${esc(cat)}</div>${items.map((x,i)=>card(x)).join('')}</section>`).join('')}
function card(x){const src=imgFor(x);return `<div class="card" onclick="openDetails(${MENU.indexOf(x)})">${src?`<img class="photo" src="${esc(src)}" alt="${esc(x.name)}">`:`<div class="photo"></div>`}<div class="info"><div class="name">${esc(x.name)}</div><div class="desc">${esc(x.description||'Tap to view dish details')}</div><div class="price">${money(x.price)}</div></div><button class="add" onclick="event.stopPropagation();add(${MENU.indexOf(x)})">ADD</button></div>`}
function openDetails(i){const x=MENU[i];document.getElementById('details').innerHTML=`${x.image?`<img src="${esc(x.image)}" alt="${esc(x.name)}">`:''}<h2>${esc(x.name)}</h2><div class="price">${money(x.price)}</div><p>${esc(x.description||'No description added yet.')}</p><p><b>${x.veg?'VEG':'NON-VEG'}</b></p><button class="add" style="width:100%" onclick="add(${i});closeModal()">ADD TO CART</button>`;document.getElementById('modal').classList.add('show')}
function closeModal(){document.getElementById('modal').classList.remove('show')}
function add(i){const x=MENU[i];let q=cart.find(c=>c.i===i);if(q)q.qty++;else cart.push({i,qty:1});updateCount()}
function updateCount(){document.getElementById('count').textContent=cart.reduce((s,x)=>s+x.qty,0)}
function openCart(){document.getElementById('cartModal').classList.add('show');renderCart()}function closeCart(){document.getElementById('cartModal').classList.remove('show')}
function renderCart(){let total=0;document.getElementById('cart').innerHTML=cart.length?cart.map(c=>{const x=MENU[c.i];total+=x.price*c.qty;return `<div style="padding:12px 0;border-bottom:1px solid #eee"><b>${esc(x.name)}</b><div style="display:flex;justify-content:space-between;margin-top:8px"><span>${money(x.price*c.qty)}</span><span><button onclick="chg(${c.i},-1)">−</button> ${c.qty} <button onclick="chg(${c.i},1)">+</button></span></div></div>`}).join(''):'<div class="empty">Cart is empty</div>';document.getElementById('total').textContent='Total: '+money(total)}
function chg(i,d){const c=cart.find(x=>x.i===i);if(!c)return;c.qty+=d;if(c.qty<=0)cart=cart.filter(x=>x.i!==i);updateCount();renderCart()}
async function placeOrder(){if(!cart.length)return alert('Cart is empty');if(!table)return alert('Please select table first');const items=cart.map(c=>{const x=MENU[c.i];return {name:x.name,price:x.price,qty:c.qty,category:x.category}});const total=items.reduce((s,x)=>s+x.price*x.qty,0);const r=await fetch('/api/orders',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({table,items,total,note:''})});const j=await r.json();if(j.ok){alert('Order placed successfully. Order #'+j.order_id);cart=[];updateCount();closeCart()}else alert('Order failed')}
if(table)document.getElementById('tableText').textContent='TABLE '+String(table).padStart(2,'0');render();
</script></body></html>"""

def db():
    con=sqlite3.connect(DB)
    con.execute('CREATE TABLE IF NOT EXISTS orders(id INTEGER PRIMARY KEY AUTOINCREMENT, table_no TEXT, items TEXT, total REAL, note TEXT, status TEXT, created_at TEXT)')
    con.commit(); return con

@app.get('/')
def home():
    return render_template_string(HTML)

@app.post('/api/orders')
def create_order():
    data=request.get_json(force=True) or {}
    items=data.get('items',[]); total=float(data.get('total',0)); table=str(data.get('table','')); note=str(data.get('note',''))
    if not table or not items: return jsonify({'ok':False,'error':'Table and items are required'}),400
    con=db(); cur=con.cursor(); cur.execute('INSERT INTO orders(table_no,items,total,note,status,created_at) VALUES(?,?,?,?,?,?)',(table,json.dumps(items,ensure_ascii=False),total,note,'New',datetime.datetime.now().isoformat(timespec='seconds'))); con.commit(); oid=cur.lastrowid; con.close()
    return jsonify({'ok':True,'order_id':oid})

@app.get('/api/orders')
def orders():
    con=db(); con.row_factory=sqlite3.Row; rows=con.execute('SELECT * FROM orders ORDER BY id DESC').fetchall(); con.close()
    return jsonify([{'id':r['id'],'table':r['table_no'],'items':json.loads(r['items'] or '[]'),'total':r['total'],'note':r['note'],'status':r['status'],'created_at':r['created_at']} for r in rows])

@app.patch('/api/orders/<int:order_id>')
def update_order(order_id):
    status=str((request.get_json(force=True) or {}).get('status','New')); con=db(); con.execute('UPDATE orders SET status=? WHERE id=?',(status,order_id)); con.commit(); con.close(); return jsonify({'ok':True})

@app.get('/health')
def health(): return 'OK'

if __name__=='__main__':
    db(); app.run(host='0.0.0.0',port=int(os.environ.get('PORT','5000')))
else:
    db()
