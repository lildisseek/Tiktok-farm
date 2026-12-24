"""mont.py out w файл… — склейка кадров рядами по 7"""
import sys
from PIL import Image
o,w=sys.argv[1],int(sys.argv[2]);a=[Image.open(x).convert("RGB") for x in sys.argv[3:]];h=int(w*a[0].height/a[0].width)
n=max(1,min(len(a),1900//w));r=(len(a)+n-1)//n
s=Image.new("RGB",(w*n,h*r))
for i,im in enumerate(a): s.paste(im.resize((w,h),Image.LANCZOS),(w*(i%n),h*(i//n)))
s.save(o,quality=92)
