from flask import Flask, redirect

def add_routes(app):
    @app.route('/home')
    def redirect_to_home():
        return redirect('file:///C:/Users/vivek/demo%20min/home.html')
