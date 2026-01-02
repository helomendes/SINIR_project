import argparse
import time
import os
import glob
from dotenv import load_dotenv

def main():
    print("Hello, World!")
    parser = argparse.ArgumentParser()

    # mudar para uma flag com valor que define o ano que será bucado
    parser.add_argument(
        '--all_since', 
        help='Generate all reports since year in --all_since <year>', 
        required=False
    )
    
    parser.add_argument(
        '--download_dir', 
        help='Download directory path', 
        required=True
    )

    args = parser.parse_args()
    all_flag = False
    if args.all_since:
        all_flag = True

    download_path = os.path.abspath(args.download_dir)
    
    try:
        glob.glob(download_path)
    except Exception as e:
        print(e)
        print(f'Invalid download path: {download_path}')
        exit()

    load_dotenv()

    try:
        dest_path = os.getenv("DEST_PATH")
    except Exception as e:
        print(e)
        print('No DEST_PATH setted in the .env file')


    time_start = time.time()




if __name__=="__main__":
    main()
