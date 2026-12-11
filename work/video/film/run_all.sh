cd /tmp/claude-0/s/938014850218/scratchpad/film
while ! grep -q "^done" build.log; do if ! pgrep -f build_film.py >/dev/null; then echo BUILD DIED; tail build.log; exit 1; fi; sleep 20; done
python3 -I post.py
node render3.js 0 0 25 5,200 > /dev/null 2>&1
rm -rf frames; mkdir frames
TOTAL=$(node -e "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://'+process.cwd()+'/film.html');console.log(Math.round(await p.evaluate(()=>window.TOTAL)*25));await b.close();})()")
Q=$((TOTAL/4+1)); for w in 0 1 2 3; do node render3.js $((w*Q)) $(((w+1)*Q)) 25 > r$w.log 2>&1 & done; wait
N=$(ls frames | wc -l); D=$(python3 -c "print($N/25)")
ffmpeg -v error -y -framerate 25 -i frames/f%05d.png -stream_loop -1 -i "/home/user/shetachim/work/video/music/Clear Air - Somewhere Sunny.mp3" -map 0:v -map 1:a -t $D -af "afade=t=in:d=2,afade=t=out:st=$(python3 -c "print($D-3)"):d=3" -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart film_v1.mp4
ls -la film_v1.mp4; echo frames $N
