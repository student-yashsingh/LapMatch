from flask import Flask, request, jsonify, render_template
from bs4 import BeautifulSoup
import requests

app = Flask(__name__)

# Headers to simulate browser requests
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.45 Safari/537.36"
}

# Function to scrape laptop data from Amazon
def scrape_amazon():
    url = "https://www.amazon.in/s?k=laptops"  # Replace with a valid Amazon URL
    response = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(response.text, "html.parser")

    laptops = []
    for item in soup.select(".s-main-slot .s-result-item"):
        title = item.select_one("h2 a span")
        price = item.select_one(".a-price-whole")
        specs = item.select(".a-text-normal")

        if title and price:
            laptops.append({
                "model": title.get_text(strip=True),
                "processor": specs[1].get_text(strip=True) if len(specs) > 1 else "N/A",
                "ram": "N/A",  # Add logic if the data is present
                "storage": "N/A",  # Add logic if the data is present
                "price": price.get_text(strip=True)
            })
    return laptops

# Function to scrape laptop data from Flipkart
def scrape_flipkart():
    url = "https://www.flipkart.com/search?q=laptops"  # Replace with a valid Flipkart URL
    response = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(response.text, "html.parser")

    laptops = []
    for item in soup.select("._1AtVbE"):
        title = item.select_one("._4rR01T")
        price = item.select_one("._30jeq3")
        specs = item.select("._3U-Vxu")

        if title and price:
            laptops.append({
                "model": title.get_text(strip=True),
                "processor": specs[0].get_text(strip=True) if len(specs) > 0 else "N/A",
                "ram": specs[1].get_text(strip=True) if len(specs) > 1 else "N/A",
                "storage": specs[2].get_text(strip=True) if len(specs) > 2 else "N/A",
                "price": price.get_text(strip=True)
            })
    return laptops

# Function to aggregate laptop data from both sources
def scrape_laptop_data():
    amazon_data = scrape_amazon()
    flipkart_data = scrape_flipkart()
    return amazon_data + flipkart_data

# API Endpoint to fetch laptops
@app.route('/api/laptops', methods=['GET'])
def get_laptops():
    laptops = scrape_laptop_data()
    return jsonify(laptops)

# API Endpoint for login
@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    if data["username"] == "testuser" and data["password"] == "password123":
        return jsonify({"status": "success", "message": f"Welcome, {data['username']}!"})
    else:
        return jsonify({"status": "fail", "message": "Invalid username or password."})

# API Endpoint for signup
@app.route('/api/signup', methods=['POST'])
def signup():
    data = request.json
    username = data.get("username")
    password = data.get("password")

    if username and password:
        return jsonify({"status": "success", "message": f"Signup successful for {username}!"})
    else:
        return jsonify({"status": "fail", "message": "Please provide valid details."})

if __name__ == "__main__":
    app.run(debug=True)
