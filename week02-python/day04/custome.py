"""
PIL库是专门用于进行图像处理的库
"""
import sys

from PIL import Image

images = []

for i in  sys.argv[1:]:
    image = Image.open(i)#打开图片
    images.append(image)#将图片加入到images列表中


"""
PIL库会自动的打开，写入，关闭文件，我们只需要进行save就行
取列表中的第一个图像，就是images[0],并将其保存到磁盘中，就是save（）
第一个参数是这个gif的名字，第二个参数，让它保存我传的所有帧数，
然后写入追加的图像，duration是指定每一帧持续的时间
loop = 0表示进行无限循环
"""
images[0].save(
    "custime.gif",save_all = True, append_images = [images[1]],
    duration = 200,loop = 0
)
