# from rembg import remove
# from PIL import Image

# # Open the input image
# input_image = Image.open("car.jpg")

# # Remove the background
# output_image = remove(input_image)

# # Save as PNG to keep transparency
# output_image.save("output.png")

from rembg import remove, new_session
from PIL import Image

# Open the input image
input_image = Image.open("douaa.png")

# St3mel le modèle l-khfif (ghir 4.7 MB)
session = new_session("u2netp")
output_image = remove(input_image, session=session)

# Save output
output_image.save("output2.png")