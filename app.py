from flask import Flask, jsonify, request
from psycopg2.extras import RealDictCursor
import database 

app = Flask(__name__)

database.init_db()

@app.route("/")
def home():
    return jsonify({"message" : "server online!"}), 200

@app.route("/pets")
def get_pets():
    conn = database.get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute(""" 
                    select * from pets
                """)
    row = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(row)

@app.route("/pets", methods=["POST"])
def create_pets():
    # info from the request 
    data = request.get_json()
    # db connection 
    conn = database.get_connection()
    cur = conn.cursor()
    #sql operation
    cur.execute(""" 
                    insert into pets
                    (name, animal, age)
                    values 
                    (%s , %s, %s)
                """, (data["name"], data["animal"], data["age"]  ) )
    # saving the transaction in db , confirmation
    conn.commit()
    cur.close()
    conn.close()

    #return 
    return jsonify({"message" : "Object created!"}), 201
        

if __name__ == "__main__":
    app.run(debug=True)