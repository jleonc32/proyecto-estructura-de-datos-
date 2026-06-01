from dotenv import load_dotenv
load_dotenv(override=True) # El override=True fuerza a que lea tu archivo .env por encima de cualquier otra cosa

from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)