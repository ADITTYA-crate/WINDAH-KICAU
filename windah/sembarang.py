import cv2
import os
import sys
import time

def frame_to_ascii(frame, new_width=160):
    # Kumpulan karakter ASCII dari gelap ke terang.
    # Saya tambahkan banyak spasi di akhir agar background putih di videomu
    # benar-benar hilang (transparan) dan gambarnya jadi jauh lebih rapi.
    chars = ["@", "#", "8", "&", "o", ":", "*", ".", " ", " ", " ", " ", " "]
    
    # Ubah gambar ke Grayscale
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Hitung rasio untuk memperbaiki masalah video yang terlihat "kotak"
    height, width = gray_frame.shape
    aspect_ratio = height / width
    
    # Video TikTok kedua menggunakan pengali 0.43 agar rasionya pas di terminal
    new_height = int(new_width * aspect_ratio * 0.43)
    
    # Ubah ukuran (resize) frame
    resized_frame = cv2.resize(gray_frame, (new_width, new_height))
    
    # Konversi pixel menjadi karakter ASCII
    ascii_frame = ""
    for y in range(new_height):
        for x in range(new_width):
            pixel_value = resized_frame[y, x]
            ascii_idx = int((pixel_value / 255) * (len(chars) - 1))
            ascii_frame += chars[ascii_idx]
        ascii_frame += "\n"
        
    return ascii_frame

def play_video_as_ascii(video_path, width=160):
    cap = cv2.VideoCapture(video_path)
    
    if not cap.isOpened():
        print("Video tidak ditemukan! Pastikan nama file p.mp4 sudah benar.")
        return

    fps = cap.get(cv2.CAP_PROP_FPS)
    delay = 1.0 / fps if fps > 0 else 0.03
    
    # Bersihkan layar HANYA SEKALI di awal
    os.system('cls' if os.name == 'nt' else 'clear')
    
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
            
        ascii_art = frame_to_ascii(frame, new_width=width)
        
        # RAHASIA ANIMASI MULUS: Menggunakan ANSI escape code "\033[H"
        # Alih-alih menghapus layar (yang bikin berkedip), ini akan
        # menimpa teks persis di posisi pojok kiri atas.
        sys.stdout.write('\033[H' + ascii_art)
        sys.stdout.flush()
        
        time.sleep(delay)
        
    cap.release()

if __name__ == "__main__":
    # Sesuai dengan screenshot kamu, file videonya bernama p.mp4
    nama_file_video = "p.mp4" 
    
    # Lebar (width) dinaikkan menjadi 160.
    # Jika terminalmu di-maximize (layar penuh), kamu bisa naikkan ke 200 atau 250!
    play_video_as_ascii(nama_file_video, width=90)