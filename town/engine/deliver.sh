#!/bin/bash
# deliver.sh папка_серии NN — проверка готового ролика: размеры, длина, громкость, лист кадров; сверка танцев → Tancy-sverka-eNN.mp4
EP=$1;N=$2;cd $EP;F=Town-E$N.mp4
ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height,nb_frames -of compact $F
ffmpeg -hide_banner -nostats -i $F -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
python3 - $EP $F $N <<'P'
import json,subprocess,sys
from PIL import Image
ep,f,n=sys.argv[1:];S=json.load(open(ep+'/ep.json'))['shots'];L=[];d=f'/tmp/f{n}';subprocess.run(['mkdir','-p',d])
for i,s in enumerate(S):
    t=(s['f0']-1+s['n']*.72)/30;p=f'{d}/{i:02d}.jpg';subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t:.3f}','-i',f'{ep}/{f}','-frames:v','1','-vf','scale=180:-1',p]);L.append(p)
W,H=Image.open(L[0]).size;c=10;o=Image.new('RGB',(c*W,-(-len(L)//c)*H))
for i,p in enumerate(L):o.paste(Image.open(p),(i%c*W,i//c*H))
o.save(f'/tmp/v{n}f.jpg',quality=84);print(o.size,len(L))
P
python3 /home/claude/town/cmp_video.py $F audio/mix.wav Tancy-sverka-e$N.mp4 2>&1 | tail -1
