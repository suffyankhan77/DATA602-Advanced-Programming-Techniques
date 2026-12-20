"""DATA 602 - Week 12 Flask extra-credit assignment."""

from flask import Flask, request
from markupsafe import escape


def create_app():
    """Create the Flask application without global variables."""
    app = Flask(__name__)
    main_page = '''
<html>
    <head>
    <title></title>
    <link rel="stylesheet" href="http://netdna.bootstrapcdn.com/bootstrap/3.3.2/css/bootstrap.min.css">
    <link rel="stylesheet" href="http://netdna.bootstrapcdn.com/font-awesome/3.2.1/css/font-awesome.min.css">
    </head>
<body>
<form class="form-horizontal" method="post" action="/calc">
<fieldset>
<!-- Form Name -->
<legend>Multiplier</legend>
<!-- Text input-->
<div class="form-group">
  <label class="col-md-4 control-label" for="textinput">Number</label>  
  <div class="col-md-4">
  <input id="textinput" type="number" name='number' placeholder="Enter a number" class="form-control input-md">
  </div>
</div>
<!-- Button -->
<div class="form-group">
  <label class="col-md-4 control-label" for="singlebutton"></label>
  <div class="col-md-4">
    <button id="singlebutton" name="singlebutton" class="btn btn-primary">Calculate</button>
  </div>
</div>
</fieldset>
</form>
<script src="http://netdna.bootstrapcdn.com/bootstrap/3.3.2/js/bootstrap.min.js"></script>
</body>
</html>
'''

    @app.route("/", methods=["GET"])
    def home():
        return main_page

    @app.route("/calc", methods=["POST"])
    def calculate():
        number_text = request.form.get("number", "").strip()
        try:
            number = float(number_text)
        except ValueError:
            return "Please enter a valid number. <a href='/'>Try again</a>", 400

        result = number * 5
        return f"<h2>{escape(number_text)} multiplied by 5 = {result:g}</h2><a href='/'>Calculate another</a>"

    return app


if __name__ == "__main__":
    create_app().run(debug=True)
