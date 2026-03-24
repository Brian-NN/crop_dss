import sys
import os
import flask
import pickle
import numpy as np
import sqlite3

print("Python version:", sys.version)
print("Flask version:", flask.__version__)
print("Current directory:", os.getcwd())
try:
    with open("model.pkl", "rb") as f:
        model = pickle.load(f)
    print("Model loaded successfully")
except Exception as e:
    print(f"Error loading model: {e}")
