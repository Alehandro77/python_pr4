import os
import time
from multiprocessing import Pool
from PIL import Image

def create_test_images(num_images):
    os.makedirs("test_images", exist_ok=True)
    
    for i in range(num_images):
        img = Image.new('RGB', (1920, 1080), color=(i*25 % 255, i*50 % 255, i*75 % 255))
        img.save(f"test_images/img_{i}.jpg")

def process_image(args):
    input_path, output_path = args
    
    try:
        img = Image.open(input_path)
        img = img.rotate(-90, expand=True)
        img = img.resize((800, 600), Image.LANCZOS)
        img = img.convert('L')
        
        os.makedirs("processed", exist_ok=True)
        img.save(output_path)
        return
    except Exception as e:
        print(f"ОШИБКА: {os.path.basename(input_path)} - {e}")

def sequential():
    files = [f for f in os.listdir("test_images") if f.endswith('.jpg')]
    
    tasks = [(f"test_images/{f}", f"processed/out_{f}") for f in files]
    
    start = time.time()
    for task in tasks:
        process_image(task)
    result = time.time() - start
    return result

def parallel():
    files = [f for f in os.listdir("test_images") if f.endswith('.jpg')]
    
    tasks = [(f"test_images/{f}", f"processed/out_{f}") for f in files]
    
    start = time.time()
    with Pool() as pool:
        pool.map(process_image, tasks)

    result = time.time() - start
    return result

if __name__ == "__main__":
    create_test_images(20)

    seq_time = sequential()
    par_time = parallel()
    print(f"Последовательно: {seq_time:.2f} сек")
    print(f"Параллельно:     {par_time:.2f} сек")
