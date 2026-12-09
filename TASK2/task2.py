art_sec={}
with open("plays.txt","r") as file:
    for line in file:
        part=line.split("|")
        art=part[1]
        sec=int(part[3])
        if art in art_sec:
          art_sec[art]+=sec
        else:
            art_sec[art]=sec
top_artists=sorted(art_sec.items(), key=lambda x: x[1], reverse=True)[:5]
cnt=1
print("Top 5 Artists:")
for artist, total_sec in top_artists:
    print(cnt, f"{artist}-{total_sec//60} minutes")
    cnt+=1
    

    
      




