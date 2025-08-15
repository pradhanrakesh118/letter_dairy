from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import datetime

# Initialize Flask app
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///letters.db'
db = SQLAlchemy(app)

# Define the Letter model
class Letter(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    letter_no = db.Column(db.Integer, unique=True, nullable=False)
    title = db.Column(db.String(100))
    description = db.Column(db.Text)
    sent_date = db.Column(db.DateTime, default=datetime.datetime.utcnow)

# Create tables if they don't exist, outside of decorator
with app.app_context():
    db.create_all()

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        # Find last letter and get next number
        last_letter = Letter.query.order_by(Letter.letter_no.desc()).first()
        next_no = last_letter.letter_no + 1 if last_letter else 1
        letter = Letter(letter_no=next_no, title=title, description=description)
        db.session.add(letter)
        db.session.commit()
        return redirect(url_for('index'))
    letters = Letter.query.order_by(Letter.letter_no).all()
    return render_template('index.html', letters=letters)

if __name__ == '__main__':
    app.run(debug=True)
