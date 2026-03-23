from flask import Flask, render_template, request

app = Flask(__name__)

# Sample mentor data
mentors = [
    {'id': 1, 'name': 'Alice Johnson', 'company': 'Tech Innovations', 'experience': 5, 'specialization': 'Machine Learning with Python'},
    {'id': 2, 'name': 'Bob Smith', 'company': 'Web Creators', 'experience': 7, 'specialization': 'Web Development (HTML/CSS/JS)'},
    {'id': 3, 'name': 'Charlie Brown', 'company': 'App Solutions', 'experience': 4, 'specialization': 'App Development (Flutter)'},
    {'id': 4, 'name': 'Diana Prince', 'company': 'Data Science Co.', 'experience': 6, 'specialization': 'Machine Learning with Python'},
    {'id': 5, 'name': 'Ethan Hunt', 'company': 'Web Wizards', 'experience': 8, 'specialization': 'Web Development (React)'},
]

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        search_query = request.form['search_query'].lower()
        filtered_mentors = [mentor for mentor in mentors if search_query in mentor['name'].lower() or search_query in mentor['specialization'].lower()]
        message = "No mentors found." if not filtered_mentors else None
        return render_template('mentors.html', mentors=filtered_mentors, message=message)
    return render_template('base.html')

@app.route('/mentors')
def mentor_dashboard():
    return render_template('mentors.html', mentors=mentors)

if __name__ == '__main__':
    app.run(debug=True)
