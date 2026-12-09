import json
import sys
if len(sys.argv)>1:
    history_file=sys.argv[1]
    year=sys.argv[sys.argv.index("--year")+1]
    if "--top" in sys.argv:
        top=int(sys.argv[sys.argv.index("--top")+1])
    else: top=5
    if "--out" in sys.argv:
        out=sys.argv[sys.argv.index("--out")+1]
    else: out=None
else:
    history_file="history.json"
    year="2026"
    top=5
    out=None
art_ms={}
track_ms={}
total_ms=0
month_ms={"01":0, "02":0, "03":0, "04":0, "05":0, "06":0, "07":0, "08":0, "09":0, "10":0, "11":0, "12":0}
with open(history_file, "r") as file:
    history=json.load(file)
for play in history:
    play_year=play["ts"][:4]
    play_month=play["ts"][5:7]
    if play_year==year:
        if play["master_metadata_track_name"]!=None and play["ms_played"]>=30000:
                artist=play["master_metadata_album_artist_name"]
                track=play["master_metadata_track_name"]
                ms=play["ms_played"]
                track_key=(track, artist)
                total_ms+=ms
                if play_month in month_ms:
                    month_ms[play_month]+=ms
                else:
                    month_ms[play_month]=ms
                if artist in art_ms:
                     art_ms[artist]+=ms
                else:
                    art_ms[artist]=ms
                if track_key in track_ms:
                    track_ms[track_key]+=1
                else:
                    track_ms[track_key]=1
top_art = sorted(art_ms.items(), key=lambda x: x[1], reverse=True)[:top]
top_track = sorted(track_ms.items(), key=lambda x: x[1], reverse=True)[:top]
min_month={}
for m in month_ms:
    min_month[m]=month_ms[m]//60000
result={
   "year":int(year), "minutes":total_ms//60000,
   "top_artists":[], "top_tracks":[], "minutes_by_month": min_month
    }
for item in top_art:
    result["top_artists"].append({"name":item[0], "minutes":item[1]//60000})
for item in top_track:
    track_name=item[0][0]
    artist_name=item[0][1]
    plays=item[1]
    result["top_tracks"].append({"name":track_name, "artist":artist_name, "plays":plays})
if out!=None:
    with open(out,"w") as file:
        json.dump(result, file, indent=2)
else:
    print(json.dumps(result,indent=2))






