import json
import sys
import os 
import uuid
from flask import Flask, request, jsonify, render_template
app=Flask(__name__)
UPLOAD_FOLDER="uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
def calculate_year_in_music(history, year, top):
    art_ms={}
    track_ms={}
    total_ms=0
    month_ms={"01":0, "02":0, "03":0, "04":0, "05":0, "06":0, "07":0, "08":0, "09":0, "10":0, "11":0, "12":0}
    for play in history:
        play_year=play["ts"][:4]
        play_month=play["ts"][5:7]
        if play_year==year:
            if play["master_metadata_track_name"]!=None and play["ms_played"]>=30000:
                artist=play["master_metadata_album_artist_name"]
                track=play["master_metadata_track_name"]
                ms=play["ms_played"]
                plays=(track, artist)
                total_ms+=ms
                if play_month in month_ms:
                    month_ms[play_month]+=ms
                else:
                    month_ms[play_month]=ms
                if artist in art_ms:
                     art_ms[artist]+=ms
                else:
                    art_ms[artist]=ms
                if plays in track_ms:
                    track_ms[plays]+=1
                else:
                    track_ms[plays]=1
    top_art = sorted(art_ms.items(), key=lambda x: x[1], reverse=True)[:top]
    top_track = sorted(track_ms.items(), key=lambda x: x[1], reverse=True)[:top]
    min_month={}
    for m in month_ms:
        min_month[m]=month_ms[m]//60000

    return {
   "year":int(year), "minutes":total_ms//60000,
   "top_artists":[{"name":artist, "minutes":ms//60000} for artist, ms in top_art],
   "top_tracks":[{"name":track, "artist":artist, "plays":cnt} for (track, artist), cnt in top_track], 
   "minutes_by_month": min_month
    }
@app.route("/histories", methods=["POST"])
def upload_history():
    data=request.get_json(silent=True)
    if not isinstance(data, list) or len(data)==0 or "ts" not in data[0]:
        return jsonify({"error":"ERROR: BODY MUST BE A VALID HISTORY JSON FILE!"})
    existing_files=os.listdir(UPLOAD_FOLDER)
    history_id=str(len(existing_files)+1)
    with open(f"{UPLOAD_FOLDER}/{history_id}.json", "w") as file:
        json.dump(data, file)
    return jsonify({"id": history_id})
@app.route("/histories/<history_id>/<format_type>", methods=["GET"])
def wrap(history_id, format_type):
    filepath = f"{UPLOAD_FOLDER}/{history_id}.json"
    if not os.path.exists(filepath):
        return jsonify({"error":"ERROR: HISTORY NOT FOUND!"})
    year=request.args.get("year")
    if not year or not year.isdigit():
        return jsonify({"error":"EROR: INVALID YEAR"})
    top = request.args.get("top", "5")
    if not top.isdigit() or int(top) < 1:
        return jsonify({"error":"ERROR: INVALID TOP-IT MUST BE A POSITIVE NUM"})
    with open(filepath, "r") as file:
        history=json.load(file)
    result=calculate_year_in_music(history, year, int(top))
    if format_type == "summary":
        return jsonify(result)
    elif format_type == "wrapped":
        return render_template("task4.html", data=result)
    else:
        return jsonify({"error":"ERROR: INVALID URL-USE SUMMARY OR WRAPPED"})
if __name__ == "__main__":
    app.run(debug=True)

   

   

