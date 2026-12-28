#!/bin/sh
# picture + mixed sound -> the film, with a soft ceiling so nothing crackles after aac
cd "$(dirname "$0")"; nice ffmpeg -nostdin -y -loglevel error -f concat -safe 0 -i out/film_list.txt -i mix/film.wav -map 0:v -map 1:a -c:v copy -af "alimiter=limit=0.82:attack=2:release=60:level=0" -ar 48000 -c:a aac -b:a 256k -shortest -movflags +faststart film_so_far.mp4
