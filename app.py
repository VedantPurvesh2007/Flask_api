# Flask_API/app.py
import sys
from pathlib import Path
# allow importing Db_TMS_Connect from parent folder
sys.path.insert(0, str(Path(__file__).parent.parent))

from flask import Flask

# create the single app here
app = Flask(__name__)

# import the modules that register routes (they must expose register_routes(app))
# order doesn't matter — they only attach routes to 'app'
from get_ShaduMati_APIs import register_routes as register_shadu
from get_Fiber_idols_APIs import register_routes as register_fiber
from get_dashboard_idols_APIs import register_routes as register_dashboard
from get_Customize_idols_APIs import register_routes as register_customize

# register all routes
register_shadu(app)
register_fiber(app)
register_dashboard(app)
register_customize(app)

@app.route('/')
def home():
    return "🪔 Trimurti API is running!"

if __name__ == "__main__":
    # use host 0.0.0.0 when deploying (pythonanywhere will configure WSGI)
    app.run(host="0.0.0.0", port=5000, debug=True)
