import base64
import argparse


parser = argparse.ArgumentParser()

parser.add_argument("filename",help="Path to the raw hash")
parser.add_argument("iterations",help="Number of iterations")

args = parser.parse_args()

try:
    with open(args.filename, "r") as file:
        raw_hash = file.read().strip()
        
except FileNotFoundError:
    print("File aint fr")
except IOError:
    print("Cant read the file bruh")

full_binary = base64.b64decode(raw_hash)

salt = full_binary[:8]
key = full_binary[8:]

final_salt = base64.b64encode(salt).decode("ascii").rstrip("=")
final_key = base64.b64encode(key).decode("ascii").rstrip("=")

print(f"sha256:{args.iterations}:{final_salt}:{final_key}") 
