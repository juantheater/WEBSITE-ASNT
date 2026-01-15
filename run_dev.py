import subprocess
import sys

def run():
    # Start virtual environment
    virtual = subprocess.Popen([".venv/scripts/activate"])
    
    # Start the Tailwind compiler
    tailwind = subprocess.Popen(["python", "manage.py", "tailwind", "start"])
    
    # Start the Django server
    django = subprocess.Popen(["python", "manage.py", "runserver"])

    try:
        virtual.wait()
        tailwind.wait()
        django.wait()
    except KeyboardInterrupt:
        virtual.terminate()
        tailwind.terminate()
        django.terminate()
        sys.exit()

if __name__ == "__main__":
    run()