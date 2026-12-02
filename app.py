"""ProcessGuard entry point. See README.md for setup."""
from ProcessGuard.app import app

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
