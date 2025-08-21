from app import create_app
from dotenv import load_dotenv
import os

# Load environment variables from .env file if it exists
load_dotenv()

app = create_app()

if __name__ == '__main__':
    # Get port from environment variable or default to 5000
    port = int(os.environ.get('PORT', 5000))
    
    # Get debug mode from environment variable or default to False
    debug = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    
    app.run(
        host='0.0.0.0',  # Makes the server externally visible
        port=port,
        debug=debug
    )
