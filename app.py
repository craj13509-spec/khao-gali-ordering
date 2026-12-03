from flask import Flask, request, jsonify, render_template_string
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)

DB = "orders.db"

MENU = [
    {
        "id": 1,
        "category": "Tandoor Gali Se - Veg Starters",
        "name": "Paneer Tikka",
        "price": 360,
        "description": "Soft paneer marinated with Indian spices and grilled to perfection."
    },
    {
        "id": 2,
        "category": "Tandoor Gali Se - Veg Starters",
        "name": "Paneer Malai Tikka",
        "price": 370,
        "description": "Creamy malai marinated paneer tikka."
    },
    {
        "id": 3,
        "category": "Tandoor Gali Se - Veg Starters",
        "name": "Paneer Kali Mirch Tikka",
        "price": 360,
        "description": "Paneer tikka with black pepper flavour."
    },
    {
        "id": 4,
        "category": "Tandoor Gali Se - Veg Starters",
        "name": "Paneer Bhatti Tikka",
        "price": 370,
        "description": "Char-grilled bhatti style paneer tikka."
    },
    {
        "id": 5,
        "category": "Tandoor Gali Se - Non Veg Starters",
        "name": "Angari Seekh Kabab",
        "price": 360,
        "description": "Juicy seekh kabab cooked with aromatic spices."
    }
]


def db():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con


def init_db():
    con = db()

    con.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            table_no TEXT,
            customer_count INTEGER DEFAULT 1,
            items TEXT,
            total REAL,
            status TEXT DEFAULT 'New',
            created_at TEXT
        )
    """)

    con.commit()
    con.close()


CUSTOMER_HTML = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>KHAO GALI</title>

<style>
* {
    box-sizing:border-box;
}

body {
    margin:0;
    font-family:Arial,sans-serif;
    background:#f8f2e8;
    color:#111;
}

.header {
    background:#005845;
    color:white;
    padding:20px 24px;
}

.logo {
    font-size:32px;
    font-weight:bold;
}

.address {
    margin-top:6px;
    font-size:16px;
}

.table {
    margin-top:20px;
    font-size:24px;
    font-weight:bold;
}

.search {
    margin:15px 24px;
}

.search input {
    width:100%;
    padding:18px;
    border:0;
    border-radius:35px;
    font-size:20px;
}

.categories {
    display:flex;
    overflow-x:auto;
    gap:8px;
    padding:5px 24px 15px;
}

.cat {
    background:white;
    border-radius:30px;
    padding:14px 25px;
    white-space:nowrap;
}

.cat.active {
    background:#005845;
    color:white;
}

.section {
    padding:5px 24px;
}

.item {
    background:white;
    border-radius:25px;
    margin:15px 0;
    padding:20px;
    display:flex;
    gap:15px;
    align-items:center;
    box-shadow:0 2px 8px #00000012;
}

.photo {
    width:120px;
    height:120px;
    border-radius:18px;
    background:#e9e4d9;
    display:flex;
    align-items:center;
    justify-content:center;
    color:#777;
    font-size:14px;
    text-align:center;
    flex-shrink:0;
}

.info {
    flex:1;
}

.name {
    font-size:22px;
    font-weight:bold;
}

.price {
    color:#005845;
    font-size:21px;
    font-weight:bold;
    margin-top:8px;
}

.desc {
    color:#666;
    margin-top:7px;
    font-size:14px;
}

button {
    border:0;
    background:#005845;
    color:white;
    padding:15px 25px;
    border-radius:30px;
    font-size:17px;
}

.bottom {
    position:fixed;
    bottom:0;
    left:0;
    right:0;
    background:#005845;
    padding:14px 24px;
    display:flex;
    gap:10px;
}

.bottom button {
    background:white;
    color:#005845;
    flex:1;
}

.modal {
    display:none;
    position:fixed;
    inset:0;
    background:#0008;
    align-items:center;
    justify-content:center;
    padding:25px;
}

.modalbox {
    background:white;
    border-radius:25px;
    padding:25px;
    width:100%;
    max-width:450px;
}

.close {
    float:right;
    background:#eee;
    color:#111;
}
</style>
</head>

<body>

<div class="header">
    <div class="logo">KHAO GALI</div>
    <div class="address">G24 • MIRACLE MILE • SECTOR 60 • GURUGRAM</div>

    <div class="table">
        TABLE {{ table_no }}
    </div>
</div>

<div class="search">
    <input id="search" placeholder="Search your favourite dish"
           onkeyup="searchDish()">
</div>

<div class="categories">
    <div class="cat active" onclick="filterCategory('ALL',this)">ALL</div>

    {% for c in categories %}
    <div class="cat" onclick="filterCategory('{{c}}',this)">
        {{c}}
    </div>
    {% endfor %}
</div>

<div class="section">
    <h2 id="sectionTitle">Menu</h2>

    <div id="menu">

    {% for item in menu %}

    <div class="item"
         data-name="{{item.name}}"
         data-category="{{item.category}}"
         onclick="showDetails({{item.id}})">

        <div class="photo">
            FOOD PHOTO
        </div>

        <div class="info">

            <div class="name">
                {{item.name}}
            </div>

            <div class="price">
                ₹{{item.price}}
            </div>

            <div class="desc">
                {{item.description}}
            </div>

        </div>

        <button onclick="event.stopPropagation(); addItem({{item.id}})">
            ADD
        </button>

    </div>

    {% endfor %}

    </div>
</div>

<div class="bottom">
    <button onclick="viewCart()">
        VIEW CART (<span id="cartCount">0</span>)
    </button>

    <button onclick="callWaiter()">
        CALL WAITER
    </button>
</div>


<div class="modal" id="details">

    <div class="modalbox">

        <button class="close" onclick="closeDetails()">
            X
        </button>

        <h2 id="detailName"></h2>

        <h3 id="detailPrice"></h3>

        <p id="detailDescription"></p>

        <button onclick="addDetailItem()">
            ADD TO CART
        </button>

    </div>

</div>


<script>

const menu = {{menu|tojson}};

let cart = [];
let selectedItem = null;

function addItem(id) {

    const item = menu.find(x => x.id === id);

    cart.push(item);

    document.getElementById("cartCount").innerText = cart.length;

    alert(item.name + " added to cart");
}


function showDetails(id) {

    selectedItem = menu.find(x => x.id === id);

    document.getElementById("detailName").innerText =
        selectedItem.name;

    document.getElementById("detailPrice").innerText =
        "₹" + selectedItem.price;

    document.getElementById("detailDescription").innerText =
        selectedItem.description;

    document.getElementById("details").style.display = "flex";
}


function closeDetails() {

    document.getElementById("details").style.display = "none";
}


function addDetailItem() {

    addItem(selectedItem.id);

    closeDetails();
}


function searchDish() {

    let text =
        document.getElementById("search").value.toLowerCase();

    document.querySelectorAll(".item").forEach(function(el) {

        let name =
            el.dataset.name.toLowerCase();

        el.style.display =
            name.includes(text) ? "flex" : "none";

    });
}


function filterCategory(category, element) {

    document.querySelectorAll(".cat")
        .forEach(x => x.classList.remove("active"));

    element.classList.add("active");

    document.querySelectorAll(".item").forEach(function(el) {

        if(category === "ALL") {
            el.style.display = "flex";
        }
        else {
            el.style.display =
                el.dataset.category === category
                ? "flex"
                : "none";
        }

    });
}


function viewCart() {

    if(cart.length === 0) {

        alert("Cart is empty");

        return;
    }

    let total = 0;

    cart.forEach(function(item) {
        total += Number(item.price);
    });

    alert(
        "Items: " + cart.length +
        "\\nTotal: ₹" + total +
        "\\n\\nOrder system ready."
    );
}


function callWaiter() {

    alert("Waiter request sent for Table {{table_no}}");
}

</script>

</body>
</html>
"""


ADMIN_HTML = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">

<title>KHAO GALI - Master</title>

<style>
body{
font-family:Arial;
background:#f4f4f4;
padding:20px;
}

h1{
color:#005845;
}

.card{
background:white;
padding:20px;
margin:15px 0;
border-radius:15px;
}

table{
width:100%;
border-collapse:collapse;
}

td,th{
padding:10px;
border-bottom:1px solid #ddd;
text-align:left;
}
</style>

</head>

<body>

<h1>KHAO GALI MASTER APP</h1>

<div class="card">

<h2>Today's Report</h2>

<p>
Total Bills:
<b>{{total_bills}}</b>
</p>

<p>
Total Customers:
<b>{{customers}}</b>
</p>

<p>
Total Sale:
<b>₹{{sale}}</b>
</p>

</div>


<div class="card">

<h2>Table Wise Report</h2>

<table>

<tr>
<th>Table</th>
<th>Bills</th>
<th>Customers</th>
<th>Sale</th>
</tr>

{% for r in table_report %}

<tr>
<td>{{r.table_no}}</td>
<td>{{r.bills}}</td>
<td>{{r.customers}}</td>
<td>₹{{r.sale}}</td>
</tr>

{% endfor %}

</table>

</div>


<div class="card">

<h2>Item Wise Sale</h2>

<p>
Orders are stored centrally in the database.
</p>

</div>

</body>
</html>
"""


@app.route("/")
def home():

    table_no = request.args.get("table", "NOT SELECTED")

    categories = sorted(
        list(set(x["category"] for x in MENU))
    )

    return render_template_string(
        CUSTOMER_HTML,
        menu=MENU,
        categories=categories,
        table_no=table_no
    )


@app.route("/admin")
def admin():

    con = db()

    rows = con.execute("""
        SELECT * FROM orders
        ORDER BY id DESC
    """).fetchall()

    con.close()

    total_bills = len(rows)

    customers = sum(
        int(r["customer_count"])
        for r in rows
    )

    sale = sum(
        float(r["total"])
        for r in rows
    )

    table_data = {}

    for r in rows:

        table = r["table_no"]

        if table not in table_data:
            table_data[table] = {
                "table_no": table,
                "bills": 0,
                "customers": 0,
                "sale": 0
            }

        table_data[table]["bills"] += 1
        table_data[table]["customers"] += int(
            r["customer_count"]
        )
        table_data[table]["sale"] += float(
            r["total"]
        )

    return render_template_string(
        ADMIN_HTML,
        total_bills=total_bills,
        customers=customers,
        sale=sale,
        table_report=list(table_data.values())
    )


@app.route("/api/orders", methods=["POST"])
def create_order():

    data = request.get_json(force=True)

    table = str(
        data.get("table", "01")
    )

    items = data.get("items", [])

    total = float(
        data.get("total", 0)
    )

    customer_count = int(
        data.get("customer_count", 1)
    )

    con = db()

    cur = con.execute("""
        INSERT INTO orders
        (table_no, customer_count, items, total, status, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        table,
        customer_count,
        str(items),
        total,
        "New",
        datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    ))

    con.commit()

    order_id = cur.lastrowid

    con.close()

    return jsonify({
        "success": True,
        "order_id": order_id
    })


@app.route("/health")
def health():

    return jsonify({
        "ok": True,
        "service": "KHAO GALI"
    })


if __name__ == "__main__":

    init_db()

    port = int(
        os.environ.get("PORT", 5000)
    )

    app.run(
        host="0.0.0.0",
        port=port
    )
