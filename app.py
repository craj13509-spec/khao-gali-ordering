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
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Tandoor Gali Se - Veg Starters",
    "name": "Paneer Malai Tikka",
    "price": 370,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Tandoor Gali Se - Veg Starters",
    "name": "Paneer Kali Mirch Tikka",
    "price": 360,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Tandoor Gali Se - Veg Starters",
    "name": "Paneer Bhatti Tikka",
    "price": 370,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Tandoor Gali Se - Veg Starters",
    "name": "Angari Seekh Kabab",
    "price": 360,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Tandoor Gali Se - Veg Starters",
    "name": "Tandoori Mushroom",
    "price": 360,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Tandoor Gali Se - Veg Starters",
    "name": "Veg Galouti (Shallow Fry)",
    "price": 370,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Tandoor Gali Se - Veg Starters",
    "name": "Soya Tandoori Chaap",
    "price": 330,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Tandoor Gali Se - Veg Starters",
    "name": "Soya Malai Chaap",
    "price": 340,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Tandoor Gali Se - Veg Starters",
    "name": "Soya Bhatti Chaap",
    "price": 350,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Tandoor Gali Se - Veg Starters",
    "name": "Tandoori Broccoli & Pineapple",
    "price": 350,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Tandoor Gali Se - Veg Starters",
    "name": "Tandoori Cheese Broccoli",
    "price": 380,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Veg Roomali Roti Rolls",
    "name": "Paneer Tikka Roll",
    "price": 250,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Veg Roomali Roti Rolls",
    "name": "Paneer Bhatti Tikka Roll",
    "price": 250,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Veg Roomali Roti Rolls",
    "name": "Paneer Malai Tikka Roll",
    "price": 250,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Veg Roomali Roti Rolls",
    "name": "Soya Bhatti Chaap Roll",
    "price": 250,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Veg Roomali Roti Rolls",
    "name": "Soya Malai Chaap Roll",
    "price": 250,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Veg Roomali Roti Rolls",
    "name": "Soya Tandoori Chaap Roll",
    "price": 250,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Veg Roomali Roti Rolls",
    "name": "Angari Seekh Roll",
    "price": 250,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Peri Peri Tikka",
    "price": 440,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Chicken Tikka",
    "price": 440,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Chicken Lemon Tikka",
    "price": 450,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Chicken Malai Tikka",
    "price": 450,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Chicken Kali Mirch Tikka",
    "price": 440,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Chicken Garlic Tikka",
    "price": 450,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Chicken Bhatti Tikka",
    "price": 470,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Chicken Reshmi Tikka",
    "price": 450,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Tandoori Chicken Full",
    "price": 620,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Afghani Chicken Full",
    "price": 640,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Tandoori Bhatti Chicken Full",
    "price": 650,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Tandoori Chicken Half",
    "price": 370,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Afghani Chicken Half",
    "price": 390,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Tandoori Bhatti Chicken Half",
    "price": 395,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Chicken Tandoori Tangri (4pc)",
    "price": 420,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Chicken Afghani Tangri (4pc)",
    "price": 440,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Chicken Bhatti Tangri (4pc)",
    "price": 450,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chicken Starters",
    "name": "Chicken Lemon Tangri (4pc)",
    "price": 440,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Biryani",
    "name": "Veg Biryani",
    "price": 390,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Biryani",
    "name": "Chicken Biryani",
    "price": 450,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chicken Kababs (Chef's Spl.)",
    "name": "Chicken Seekh Gilafi",
    "price": 450,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chicken Kababs (Chef's Spl.)",
    "name": "Chicken Makhmali Seekh",
    "price": 430,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Mutton Kababs (Chef's Spl.)",
    "name": "Mutton Seekh Makhmali (6pc)",
    "price": 490,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Mutton Kababs (Chef's Spl.)",
    "name": "Mutton Seekh Kebab (6pc)",
    "price": 495,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Mutton Kababs (Chef's Spl.)",
    "name": "Mutton Galauti Kebab (Shallow Fry)",
    "price": 495,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Fish Tikka / Fish Kabab",
    "name": "Fish Tikka (Seasonal)",
    "price": 630,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Fish Tikka / Fish Kabab",
    "name": "Afghani Fish Tikka (Seasonal)",
    "price": 650,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Fish Tikka / Fish Kabab",
    "name": "Fish Lemon Tikka (Seasonal)",
    "price": 650,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Fish Tikka / Fish Kabab",
    "name": "Bhatti Fish Tikka (Seasonal)",
    "price": 680,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Non Veg Roomali Roti Rolls",
    "name": "Chicken Seekh Roll",
    "price": 295,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Non Veg Roomali Roti Rolls",
    "name": "Chicken Makhmali Roll",
    "price": 295,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Non Veg Roomali Roti Rolls",
    "name": "Chicken Tikka Roll",
    "price": 295,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Non Veg Roomali Roti Rolls",
    "name": "Chicken Malai Tikka Roll",
    "price": 295,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Non Veg Roomali Roti Rolls",
    "name": "Chicken Bhatti Tikka Roll",
    "price": 295,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Non Veg Roomali Roti Rolls",
    "name": "Mutton Seekh Kebab Roll",
    "price": 295,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Non Veg Roomali Roti Rolls",
    "name": "Mutton Makhmali Kebab Roll",
    "price": 295,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Bread",
    "name": "Roomali",
    "price": 30,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Bread",
    "name": "Khamiri Tandoori Roti",
    "price": 30,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Bread",
    "name": "Butter Roti",
    "price": 40,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Bread",
    "name": "Plain Naan",
    "price": 40,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Bread",
    "name": "Butter Naan",
    "price": 55,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Bread",
    "name": "Garlic Naan",
    "price": 60,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Bread",
    "name": "Lachha Parantha",
    "price": 60,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Bread",
    "name": "Ajwain Parantha",
    "price": 65,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Bread",
    "name": "Mint Parantha",
    "price": 65,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Bread",
    "name": "Green Chilly Parantha",
    "price": 65,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Bread",
    "name": "Red Chilly Parantha",
    "price": 65,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Gali Se - Soups",
    "name": "Thukpa Soup",
    "price": 250,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Gali Se - Soups",
    "name": "Thukpa Soup (Non-Veg)",
    "price": 270,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Gali Se - Soups",
    "name": "Tom Yum Soup",
    "price": 250,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Gali Se - Soups",
    "name": "Tom Yum Soup (Non-Veg)",
    "price": 270,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Gali Se - Soups",
    "name": "Lemon Coriander Soup",
    "price": 250,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Gali Se - Soups",
    "name": "Lemon Coriander Soup (Non-Veg)",
    "price": 270,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Gali Se - Soups",
    "name": "Manchow Soup",
    "price": 250,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Gali Se - Soups",
    "name": "Manchow Soup (Non-Veg)",
    "price": 270,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Gali Se - Soups",
    "name": "Hot & Sour Soup",
    "price": 250,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Gali Se - Soups",
    "name": "Hot & Sour Soup (Non-Veg)",
    "price": 270,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Gali Se - Soups",
    "name": "Sweet Corn Soup",
    "price": 250,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Gali Se - Soups",
    "name": "Sweet Corn Soup (Non-Veg)",
    "price": 270,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Veg. Starters",
    "name": "Honey Chilly Potatoes",
    "price": 330,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Veg. Starters",
    "name": "Crispy Mushroom",
    "price": 380,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Veg. Starters",
    "name": "Chilly Mushroom",
    "price": 380,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Veg. Starters",
    "name": "Chilly Paneer",
    "price": 380,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Veg. Starters",
    "name": "Spring Rolls",
    "price": 290,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Veg. Starters",
    "name": "Stir Fry Veggies",
    "price": 420,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Veg. Starters",
    "name": "Steamed Veggies",
    "price": 420,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Veg. Starters",
    "name": "Crispy Chilly Lotus Stem",
    "price": 380,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Veg. Starters",
    "name": "Manchurian Dry",
    "price": 380,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Veg. Starters",
    "name": "Water Chestnut with Crispy Peppercorn",
    "price": 450,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Non-Veg. Starters",
    "name": "Kung Pao Chicken Dry",
    "price": 470,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Non-Veg. Starters",
    "name": "Chilly Chicken Dry",
    "price": 460,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Non-Veg. Starters",
    "name": "Honey Chilly Chicken Dry",
    "price": 470,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Non-Veg. Starters",
    "name": "Chicken Lollypop (8 Pc)",
    "price": 420,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Non-Veg. Starters",
    "name": "Chicken Wings in Schezwan Style",
    "price": 470,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Non-Veg. Starters",
    "name": "Chicken Black Pepper Dry",
    "price": 490,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Non-Veg. Starters",
    "name": "Chicken Dry Red Chilli",
    "price": 440,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Non-Veg. Starters",
    "name": "Beijing Chicken Dry (Chef's Spl.)",
    "price": 470,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Non-Veg. Starters",
    "name": "Chicken in Black Bean Sauce Dry",
    "price": 470,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Non-Veg. Starters",
    "name": "Basil Chilly Chicken Dry (Chef's Spl.)",
    "price": 480,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Non-Veg. Starters",
    "name": "Chicken Spring Rolls",
    "price": 330,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Chinese Non-Veg. Starters",
    "name": "Chicken Manchurian Dry",
    "price": 470,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Dimsums",
    "name": "Steamed Dimsums",
    "price": 270,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Dimsums",
    "name": "Steamed Dimsums (Non-Veg)",
    "price": 290,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Dimsums",
    "name": "Pan Fried Dimsums",
    "price": 270,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Dimsums",
    "name": "Pan Fried Dimsums (Non-Veg)",
    "price": 290,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Dimsums",
    "name": "Tandoori Dimsums",
    "price": 290,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Dimsums",
    "name": "Tandoori Dimsums (Non-Veg)",
    "price": 310,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Dimsums",
    "name": "Bhatti Tandoori Dimsums",
    "price": 300,
    "veg": true,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Dimsums",
    "name": "Bhatti Tandoori Dimsums (Non-Veg)",
    "price": 320,
    "veg": false,
    "description": "",
    "available": true,
    "image": ""
  },
  {
    "category": "Di
