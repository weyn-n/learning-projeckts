from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3

APP_NAME = "User Auth"
BD_PATH = "Users.db"
TABLE_NAME = "users"

app = Flask(__name__)
app.config["SECRET_KEY"]