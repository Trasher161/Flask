from flask import Flask

app = Flask(__name__)


@app.route('/')
def index():
    # Welcome Page
    return """
    <h1>Welcome to the Puppy Latin Converter!</h1>
    <p>To use this site, go to: <code>/puppy_latin/&lt;name&gt;</code></p>
    <p>Example: <code>/puppy_latin/Rufus</code> or <code>/puppy_latin/Sparky</code></p>
    """


@app.route('/puppy_latin/<name>')
def puppylatin(name):
    """
    Puppy Latin Rules:
    - If the name does NOT end in 'y' or 'Y', add 'y' to the end.
      Rufus -> Rufusy, Spot -> Spoty
    - If the name DOES end in 'y' or 'Y', replace the 'y' with 'iful'.
      Sparky -> Sparkiful, Spoty -> Spotiful
    """
    if not name:
        return "<h1>Please provide a puppy name in the URL.</h1>"

    if name[-1].lower() == 'y':
        puppy_name = name[:-1] + "iful"
    else:
        puppy_name = name + "y"

    return f"""
    <h1>Puppy Latin Result</h1>
    <p>Original Name: <strong>{name}</strong></p>
    <p>Puppy Latin: <strong>{puppy_name}</strong></p>
    """


if __name__ == '__main__':
    app.run(debug=True)
