cd /home/user/claude-video/edit
rm -f p?.mp4 p1?.mp4 full.done
seq 0 11 | xargs -P4 -I{} /opt/vv/bin/python comp3.py {} 12 2>comp.log
for i in $(seq 0 11); do echo "file p$i.mp4"; done > c.txt
ffmpeg -v error -y -f concat -safe 0 -i c.txt -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset fast -crf 18 -maxrate 10M -bufsize 20M -profile:v high -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart DailyDimsum_TikTok_final.mp4
echo ok > full.done
