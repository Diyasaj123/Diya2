import requests
import io
from PIL import Image

# Create a dummy image
img = Image.new('RGB', (224, 224), color = 'red')
img_byte_arr = io.BytesIO()
img.save(img_byte_arr, format='JPEG')
img_byte_arr.seek(0)

url = 'http://127.0.0.1:8000/api/predict/preterm-delivery/'
files = {'image': ('dummy.jpg', img_byte_arr, 'image/jpeg')}

response = requests.post(url, files=files)
print(response.status_code)
print(response.json())
