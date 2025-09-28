from rembg import remove 
from PIL import Image 

input_path = 'cuyo.jpg'  
output_path = 'cuyo-background.png' 

input_image = Image.open(input_path)
output_image = remove(input_image)

output_image.save(output_path)
Image.open (output_path)