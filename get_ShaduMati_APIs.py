from flask import jsonify
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import Db_TMS_Connect

def register_routes(app):
    @app.route('/shadumati-idols', methods=['GET'])
    def get_shadumati_idols():
        Db = Db_TMS_Connect.connect_to_database()
        Cursor = Db.cursor(dictionary=True)

        try:
            Cursor.execute("""
                SELECT i.name, i.size, i.price, img.image_url
                FROM idol i
                LEFT JOIN idol_images img ON i.idol_id = img.idol_id
                WHERE i.category_id = 1
                ORDER BY i.idol_id
            """)
            idols = Cursor.fetchall()
            return jsonify(idols)

        except Exception as e:
            return jsonify({"error": str(e)})

        finally:
            Cursor.close()
            Db.close()
