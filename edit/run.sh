cd /home/user/claude-video/edit
while [ ! -e mt.done ]; do sleep 2; done
rm -f gfx/f/* p?.mp4 full.done
for k in 0 1 2 3; do node gfx/shot.js $k 4 & done; wait
seq 0 7 | K=0.6666667 xargs -P4 -I{} /opt/vv/bin/python comp3.py {} 8 2>comp.log
for i in 0 1 2 3 4 5 6 7; do echo "file p$i.mp4"; done > c.txt
ffmpeg -v error -y -f concat -safe 0 -i c.txt -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset fast -crf 22 -maxrate 4M -bufsize 8M -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart preview_penuh_B.mp4
echo ok > full.done
