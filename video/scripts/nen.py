"""Tạo 3 phông: rõ nét, mờ (cận cảnh), lạnh (lúc căng thẳng)."""
from PIL import Image,ImageFilter,ImageEnhance
a=Image.open('out/nen.png').convert('RGB');a.save('public/nen0.jpg',quality=90)
b=a.filter(ImageFilter.GaussianBlur(13));b.save('public/nen1.jpg',quality=88)
c=ImageEnhance.Brightness(ImageEnhance.Color(b).enhance(.45)).enhance(.62);r,g,u=c.split()
Image.merge('RGB',(r.point(lambda v:int(v*.86)),g.point(lambda v:int(v*.97)),u.point(lambda v:min(255,int(v*1.22))))).save('public/nen2.jpg',quality=88)
