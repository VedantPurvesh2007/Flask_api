from flask import jsonify
import Db_TMS_Connect

def register_routes(app):
    """
    Registers the /customize-idols route.
    Call this from your main app (app.py).
    """

    @app.route('/customize-idols', methods=['GET'])
    def get_customize_idols():
        # Connect to DB
        Db = Db_TMS_Connect.connect_to_database()
        Cursor = Db.cursor(dictionary=True)

        try:
            # Fetch customize idols (category_id = 3)
            Cursor.execute("""
                SELECT i.name, i.size, i.price, img.image_url
                FROM idol i
                LEFT JOIN idol_images img ON i.idol_id = img.idol_id
                WHERE i.category_id = 3
                ORDER BY i.idol_id
            """)
            idols = Cursor.fetchall()
            return jsonify(idols)

        except Exception as e:
            return jsonify({"error": str(e)}), 500

        finally:
            Cursor.close()
            Db.close()
