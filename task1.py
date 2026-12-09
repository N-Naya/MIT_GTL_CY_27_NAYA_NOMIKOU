total_sec=0
art_sec={}
with open("plays.txt","r") as file:
    for line in file:
        part=line.split("|")
        artist=part[1]
        sec=int(part[3])
        total_sec+=sec
        if artist in art_sec:
          art_sec[artist]+=sec
        else:
            art_sec[artist]=sec
total_min=total_sec//60
top_artist=max(art_sec,key=art_sec.get)
top_min=art_sec[top_artist]//60
print("minutes listened:",total_min,"min")
print("top artist:",top_artist,top_min,"min")
            

