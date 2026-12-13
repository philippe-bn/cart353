import os, shutil, psutil
import io
import json
from flask import Flask, request, redirect, url_for, render_template, jsonify, session
import heeger_bergen
from datetime import datetime
from dotenv import load_dotenv
import boto3
from botocore.client import Config
from flask_pymongo import PyMongo
from pymongo import ReturnDocument
from bson.objectid import ObjectId

load_dotenv()

# for MongoDB
db_user = os.getenv('MONGODB_USERNAME')
db_pass = os.getenv('MONGODB_PASSWORD')
uri = os.getenv("MONGODB_URI")

# for r2 cloud hosting
# Initialize R2 S3-compatible client
s3 = boto3.client(
    service_name="s3",
    endpoint_url=f"https://{os.getenv('R2_ACCOUNT_ID')}.r2.cloudflarestorage.com",
    aws_access_key_id=os.getenv("R2_ACCESS_KEY_ID"),
    aws_secret_access_key=os.getenv("R2_SECRET_ACCESS_KEY"),
    region_name="auto",  # R2 requires 'auto'
    config=Config(signature_version="s3v4")
)

BUCKET_NAME = os.getenv("R2_BUCKET_NAME")

db_name = os.getenv('DATABASE_NAME')
uri = uri+f"/{db_name}?retryWrites=true&w=majority"
app = Flask(__name__)
# set a config var
app.config["MONGO_URI"] = uri
app.secret_key = 'BAD_SECRET_KEY' # needed to sign the session cookie ( uses a placeholder like this for testing)
# UPLOAD_FOLDER = 'static/uploads'
# ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
# app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
# app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024 # 16 MB limit

mongo = PyMongo(app)
try:
    #get details of the client
    print (mongo.cx)
    print (mongo.db)
    print("You successfully connected to MongoDB!")
    # res = mongo.db.concrete.insert_one({"test":"hello"})
except Exception as e:
    print(e)

# Adapted from: Skyla 
# build the info session dictionary: this visitor's session values + live system stats
def read():
    info = {
        "clicks": session.get("clicks", 0),
        "tab_leaves": session.get("tab_leaves", 0),
        "first_visit": session.get("first_visit"),
        "city": session.get("city"),
        "region": session.get("region"),
        "org": session.get("org"),
    }

    # live stats are not saved, they are measured fresh each time from js 
    info.update({
        "ram_free_gb": round(psutil.virtual_memory().available / 1e9, 1), # turns into gb and rounds to nearest 10th 
        "ram_total_gb": round(psutil.virtual_memory().total / 1e9, 1), # ''
        "disk_free_gb": round(shutil.disk_usage(os.path.expanduser("~")).free / 1e9, 1),
        "disk_total_gb": round(shutil.disk_usage(os.path.expanduser("~")).total / 1e9, 1),
    })
    return info

@app.route('/')
def title():
    presigned_url = s3.generate_presigned_url(
                    "get_object",
                    Params={"Bucket": BUCKET_NAME, "Key": "original.png"},
                    ExpiresIn=3600,
                    )
    return render_template("title.html", 
                           presigned=presigned_url)


@app.route('/index')
def index():
    if "first_visit" not in session:  # first visit from this browser, only saved once
        session["first_visit"] = datetime.now().isoformat(timespec="seconds")

    count, output = counter()
    print("Counter loaded in")
    info = read()
    print("Info was read")    
    heeger_bergen.execute(count, info, io, mongo, s3, BUCKET_NAME, json)
    print("Rendering index.html now...")
    return render_template("index.html", 
                           output=output,
                           info=info)

@app.route('/timeline')
def timeline_page():
    return render_template("timeline.html")

# Handles retrieving images from the cloud
@app.route('/pastUploads')
def pastUploads():
    signed_urls =[]
    # retrieve db data
    try:
        results = mongo.db.concrete.find({"_id":{"$nin": [ObjectId('6b1efad48620687c7e2a1c80')]}}) #return all the file names and ignore the counter
        json_array = list(results)
        for el in json_array:
            presigned_url = s3.generate_presigned_url(
                "get_object",
                Params={"Bucket": BUCKET_NAME, "Key": el ['imagePath']},
                ExpiresIn=3600,
                )
            signed_urls.append(presigned_url)
        print("Images from Cloudflare retrieved")
        return ({"test-response":json_array,"presigned":signed_urls})
    except Exception as e:
        print("Error retrieving images from cloud")
        print(e)
        return ({"test-response": e})


def counter():
    try:
        countDataUpdated = mongo.db.concrete.find_one_and_update(
                {"_id": ObjectId('6b1efad48620687c7e2a1c80')}, # everytime i reboot it, update this with new counter
                {"$inc": {"count": 1}},
                return_document=ReturnDocument.AFTER)
        # print("Updated document:")
        # print(countDataUpdated)
        count = countDataUpdated["count"]
        output = "The wall has been visited {count} times.".format(count=count)
        
        return count, output
    # except:
        count = 0
        countData = mongo.db.concrete.insert_one({"count":count})
    except Exception as e:
        print(e)

# Add one to an event (clicks or tab_leaves), store in the session, return totals
@app.route("/log", methods=["POST"])
def log():
    event = (request.get_json(silent=True) or {}).get("event")
    if event in ("clicks", "tab_leaves"):  # ignore anything else
        session[event] = session.get(event, 0) + 1
    return jsonify(read())

# Read-only route for the buttons (does not count as a click)
@app.route("/info")
def info_route():
    return jsonify(read())


# The page refreshes location and network details on each load and posts them here.
@app.route("/location", methods=["POST"])
def location():
    data = request.get_json(silent=True) or {}
    session["city"] = data.get("city")
    session["region"] = data.get("region")
    session["org"] = data.get("org")

    return jsonify(read())

# app.run(debug = True)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port="port")

