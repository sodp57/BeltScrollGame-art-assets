from PIL import Image
a=Image.open('sheet.png'); n=a.height//320
for i in range(0,n,5): a.crop((0,320*i,a.width,320*min(n,i+5))).resize((2304,int(320*min(5,n-i)*.75)),0).save(f'p{i//5}.png')
print(n)
