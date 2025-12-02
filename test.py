import sys
import os

print("=== Testing Environment ===")
print("Python version:", sys.version)
print("Current directory:", os.getcwd())
print("Files in directory:", os.listdir('.'))

print("\n=== Checking Dependencies ===")

try:
    import flask
    print("✅ Flask installed - Version:", flask.__version__)
except ImportError as e:
    print("❌ Flask not installed - Error:", e)

try:
    import pandas
    print("✅ Pandas installed - Version:", pandas.__version__)
except ImportError as e:
    print("❌ Pandas not installed - Error:", e)

try:
    import numpy
    print("✅ Numpy installed - Version:", numpy.__version__)
except ImportError as e:
    print("❌ Numpy not installed - Error:", e)

try:
    import sklearn
    print("✅ Scikit-learn installed - Version:", sklearn.__version__)
except ImportError as e:
    print("❌ Scikit-learn not installed - Error:", e)

try:
    import pyarrow
    print("✅ PyArrow installed - Version:", pyarrow.__version__)
except ImportError as e:
    print("❌ PyArrow not installed - Error:", e)

print("\n=== Checking Folder Structure ===")
if os.path.exists('datasets'):
    print("✅ datasets folder exists")
    print("   Files in datasets:", os.listdir('datasets'))
else:
    print("❌ datasets folder missing")

if os.path.exists('models'):
    print("✅ models folder exists") 
    print("   Files in models:", os.listdir('models'))
else:
    print("❌ models folder missing")

if os.path.exists('templates'):
    print("✅ templates folder exists")
    print("   Files in templates:", os.listdir('templates'))
else:
    print("❌ templates folder missing")