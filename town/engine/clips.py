"""clips.py выход столбцов имя … — лист роликов танцев: 8 кадров на ролик"""
import subprocess,sys
from PIL import Image,ImageDraw
out,c=sys.argv[1],int(sys.argv[2]);N=sys.argv[3:];rows=[];w_,h_=78,138
for n in N:
    p=f'/home/claude/dances/{n}.mp4';d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout.strip() or 0)
    subprocess.run(['ffmpeg','-v','quiet','-y','-i',p,'-vf',f'fps={8/max(d,1):.4f},scale={w_-4}:{h_-6}:force_original_aspect_ratio=decrease:force_divisible_by=2,pad={w_}:{h_}:(ow-iw)/2:(oh-ih)/2,tile=8x1','-frames:v','1',f'/tmp/dl_{n}.jpg']);rows.append((n,d))
W=w_*8+76;o=Image.new('RGB',(W*c,-(-len(rows)//c)*h_));dr=ImageDraw.Draw(o)
for i,(n,d) in enumerate(rows):
    x,y=i%c*W,i//c*h_
    try:o.paste(Image.open(f'/tmp/dl_{n}.jpg'),(x+76,y))
    except Exception as e:print(n,str(e)[:60])
    dr.text((x+2,y+55),f"{n[:11]}\n{d:.1f}s",fill='yellow')
o.save(out,quality=84);print(o.size)
