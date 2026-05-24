import os
import time
from multiprocessing import Pool
from PIL import Image

SOURCE_DIR = "source_images"
OUTPUT_DIR = "processed"
NUM_IMAGES = 20
TARGET_SIZE = (800, 600)


def create_test_images():
    if not os.path.exists(SOURCE_DIR):
        os.makedirs(SOURCE_DIR)

    if len(os.listdir(SOURCE_DIR)) >= NUM_IMAGES:
        return

    print("Генерация тестовых изображений...")
    for i in range(NUM_IMAGES):
        img = Image.new("RGB", (1920, 1080), color=(i * 10, 100, 200 - i * 5))
        img.save(os.path.join(SOURCE_DIR, f"img_{i}.jpg"))
    print("Тестовые изображения созданы.")


def process_single_image(filename):
    source_path = os.path.join(SOURCE_DIR, filename)
    output_path = os.path.join(OUTPUT_DIR, f"out_{filename}")

    try:
        with Image.open(source_path) as img:
            img = img.transpose(Image.ROTATE_270)
            img = img.resize(TARGET_SIZE, Image.LANCZOS)
            img = img.convert("L")
            img.save(output_path)
    except Exception as e:
        print(f"Ошибка при обработке файла {filename}: {e}")

def run_sequential(files):
    for file in files:
        process_single_image(file)


def run_parallel(files):
    with Pool() as pool:
        pool.map(process_single_image, files)

if __name__ == "__main__":
    create_test_images()

    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    files_to_process = [
        f for f in os.listdir(SOURCE_DIR) if f.lower().endswith(".jpg")
    ]

    print(f"\nНайдено файлов для обработки: {len(files_to_process)}")
    print("-" * 50)

    start_time = time.perf_counter()
    run_sequential(files_to_process)
    seq_time = time.perf_counter() - start_time
    print(f"Последовательная обработка завершена за: {seq_time:.4f} сек.")

    for f in os.listdir(OUTPUT_DIR):
        os.remove(os.path.join(OUTPUT_DIR, f))

    start_time = time.perf_counter()
    run_parallel(files_to_process)
    para_time = time.perf_counter() - start_time
    print(f"Параллельная обработка завершена за:     {para_time:.4f} сек.")
    print("-" * 50)

    if para_time < seq_time:
        speedup = seq_time / para_time
        print(f"Параллельный режим быстрее в {speedup:.2f} раз(а).")