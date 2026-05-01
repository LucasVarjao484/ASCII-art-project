from PIL import Image
from PIL import ImageOps

with Image.open("Cat03.jpg") as im:
    a = ImageOps.grayscale(im)
    b = ((im.size[1]*255)/im.size[0])   
    a = a.resize((255, int(b)))
    carac = ['@', '$', '#', '&', '%', 'X', 'L', 'x', '*', '+', ';', ':', '.', ' ']
    d = list(a.get_flattened_data())
    e = list(d)
    for i in range(len(d)):
        pos = int(d[i])
        if pos <= 20:
            e[i] = carac[13]
        elif pos <= 40:
            e[i] = carac[12]
        elif pos <= 58:
            e[i] = carac[11]
        elif pos <= 76:
            e[i] = carac[10]
        elif pos <= 94:
            e[i] = carac[9]
        elif pos <= 112:
            e[i] = carac[8]
        elif pos <= 130:
            e[i] = carac[7]
        elif pos <= 148:
            e[i] = carac[6]
        elif pos <= 166:
            e[i] = carac[5]
        elif pos <= 184:
            e[i] = carac[4]
        elif pos <= 202:
            e[i] = carac[3]
        elif pos <= 220:
            e[i] = carac[2]
        elif pos <= 238:
            e[i] = carac[1]
        elif pos <= 256:
            e[i] = carac[0]
    with open("cat.txt", "w") as f:
        print(im.size)
        larg = int(a.size[0])
        alt = int(a.size[1])
        for i in range(alt):
            for j in range(larg):
                f.write(str(e[i * larg + j]) + " ")
            f.write("\n")
        #im.show()

