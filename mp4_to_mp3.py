from moviepy import VideoFileClip
import sys
import os

def mp4_to_mp3(input_path, output_path=None):
    base_input_path = r"./video"
    base_output_path = r"./audio"

    os.makedirs(base_output_path, exist_ok=True)

    if not output_path:
        filename = os.path.basename(input_path)
        output_path = os.path.join(base_output_path, os.path.splitext(filename)[0] + ".mp3")
    
    input_path = os.path.join(base_input_path, input_path)
    print(f"변환 중: {input_path} → {output_path}")

    video = VideoFileClip(input_path)
    video.audio.write_audiofile(output_path)
    video.close()
    print("완료!")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("사용법: python mp4_to_mp3.py 파일명.mp4")
    else:
        mp4_to_mp3(sys.argv[1])