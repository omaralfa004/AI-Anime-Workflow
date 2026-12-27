set -e
C=clips
# file start_frame-based segments: file ss frames
rm -f seg_*.mp4 list.txt; i=0
while read f ss n; do i=$((i+1)); s=$(printf seg_%02d.mp4 $i)
ffmpeg -v error -y -ss $ss -i $C/$f -an -vf "fps=24,scale=1920:1080:flags=lanczos,setsar=1,format=yuv420p" -frames:v $n -c:v libx264 -preset veryfast -crf 15 -bf 2 -video_track_timescale 24000 $s </dev/null
echo "file $s" >> list.txt; echo "$s $f want $n got $(ffprobe -v error -count_packets -show_entries stream=nb_read_packets -of csv=p=0 $s)"
done < segs.txt
ffmpeg -v error -y -f concat -i list.txt -c copy video.mp4
