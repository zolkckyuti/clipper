# bash stick/look.sh <video> <out.jpg>: a 5-wide sheet of frames through the video, plus size, length and loudness
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"); ffmpeg -v error -y -ss 0.4 -i "$1" -vf "fps=$(python3 -c "print(30/$D)"),scale=480:-1,tile=5x6" -frames:v 1 "$2"
ffprobe -v error -show_entries stream=codec_type,width,height,duration -of csv=p=0 "$1"; ffmpeg -nostats -i "$1" -vn -af ebur128 -f null - 2>&1 | grep -E "^ +I:" | tail -1
