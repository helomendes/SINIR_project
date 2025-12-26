import argparse
import time
import os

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
        '--download_directory', 
        help='Download directory path', 
        required=True
    )

    args = parser.parse_args()
    all_flag = False
    if args.a:
        all_flag = True

    download_path = os.path.abspath(args.download_directory)

    time_start = time.time()



if __name__=="__main__":
    main()
