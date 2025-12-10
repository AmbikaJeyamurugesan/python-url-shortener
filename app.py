from flask import Flask, jsonify, request, redirect
from database import init_db, db
from models import Url
from utils import generate_short_code
import re

app = Flask(__name__)
init_db(app)

url_pattern = re.compile(
    r'^(https?:\/\/)[\w\-]+(\.[\w\-]+)+[/#?]?.*$'
)

@app.route('/shorten', methods=["POST"])
def shorten_url():
    data = request.get_json()
    
    if not data or "url" not in data:
        return jsonify({"error": "URL is required"}), 400
    
    original_url = data["url"].strip()
    
    if not url_pattern.match(original_url):
        return jsonify({"error": "Invalid user format"}), 400
    
    existing = Url.query.filter_by(original_url=original_url).first()
    if existing:
        return jsonify({
            "original_url": existing.original_url,
            "short_url": f"http://localhost:5000/{existing.short_code}",
            "message": "URL already shortened earlier"
        }), 200
    
    short_code = generate_short_code()
    
    while Url.query.filter_by(short_code=short_code).first():
        short_code = generate_short_code()
        
    new_entry = Url(original_url=original_url, short_code=short_code)
    db.session.add(new_entry)
    db.session.commit()
    
    short_url = f"http://localhost:5000/{short_code}"
    return jsonify({
        "original_url": original_url,
        "short_url": short_url
    }), 201
    
@app.route('/<short_code>')
def redirect_to_original(short_code):
    entry = Url.query.filter_by(short_code=short_code).first()
    
    if not entry:
        return jsonify({"error": "Short URL not found"}), 404
    return redirect(entry.original_url)

if __name__ == '__main__':
    app.run(debug=True)