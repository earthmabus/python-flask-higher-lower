from flask import Flask
import random

number_to_guess = random.randint(0, 9)

app = Flask(__name__)

@app.route("/")
def index():
    return ('<h1>Guess a number between 0 and 9</h1>'
            '<img src="https://media4.giphy.com/media/v1.Y2lkPTc5MGI3NjExZnVnYWxxeWE3M3lzNzUyeHp2N25xNHhpemZ0aG96dnIybWpzN3NudiZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/Qwr5H54ZhhpLjYzpvG/giphy.gif"/>')

@app.route("/<int:number>")
def guessed_number(number: int):
    retval = ""
    if number < number_to_guess:
        retval = '<h1 style="color: red">You guessed too low</h1><img src="https://media3.giphy.com/media/v1.Y2lkPTc5MGI3NjExZnA2bjJsZWJnNW9kOWM4emFsa25lemprZ3o5cHk4MG03ZDBkM3diMyZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/CM1rHbKDMH2BW/giphy.gif"/>'
    elif number > number_to_guess:
        retval = '<h1 style="color: red">You guessed too high</h1><img src="https://media1.giphy.com/media/v1.Y2lkPTc5MGI3NjExcGJnM2V0cnphMjNxN2MxNzBicW10bm96bnI3YTZ4b2luNmRrMWVyZCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/uUvyQdPSl8dhu/giphy.gif"/>'
    else:
        retval = '<h1 style="color: green">You guessed correctly!<h1><img src="https://media3.giphy.com/media/v1.Y2lkPTc5MGI3NjExbHNlYXN1cGxneHd1OWcyeDNxYWhkb3BrdDN5d3gxNDJxYnVyZzBrbSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/HJibfnd7xqk5hAMD4v/giphy.gif"/>'
    return retval

if __name__ == "__main__":
    app.run(debug=True)
