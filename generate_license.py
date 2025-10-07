import argparse
import time
from utils_jwt import encode_license

parser = argparse.ArgumentParser()
parser.add_argument("--product-id", required=True)
parser.add_argument("--product", required=True)
parser.add_argument("--features", nargs="+", required=True)
parser.add_argument("--expiration-days", type=int, required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--version", required=True)
parser.add_argument("--mac-addr", default=None)
parser.add_argument("--product-codes",nargs="+",required=True)          #add this line new
args = parser.parse_args()



license_data = {
    "product_id": args.product_id,
    "product": args.product,
    "features": args.features,
    "expiration_days": args.expiration_days,
    "license_type": args.type,
    "version": args.version,
    "mac_addr": args.mac_addr,
    "issued_at": time.time(),
    "product_codes": args.product_codes,                #we add this line in code new
}



token = encode_license(license_data)
print("\nLICENSE TOKEN:\n")
print(token)
print("\nUse this token in requests.\n")
