from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def index():
    # Home page with the username form
    return render_template('index.html')


@app.route('/report')
def report():
    """
    Check the username for the 3 requirements:
    1. Must contain a lowercase letter
    2. Must contain an uppercase letter
    3. Must end in a number
    """
    username = request.args.get('username', '')

    has_lowercase = any(ch.islower() for ch in username)
    has_uppercase = any(ch.isupper() for ch in username)
    ends_with_number = username[-1].isdigit() if username else False

    passed = has_lowercase and has_uppercase and ends_with_number

    return render_template(
        'report.html',
        username=username,
        has_lowercase=has_lowercase,
        has_uppercase=has_uppercase,
        ends_with_number=ends_with_number,
        passed=passed
    )


if __name__ == '__main__':
    app.run(debug=True)
