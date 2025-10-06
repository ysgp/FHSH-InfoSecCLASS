import base64
import binascii

def decode_natas8_secret(encoded_hex_string: str) -> str:
    """
    反轉 Natas 8 的編碼函數：base64_decode(strrev(hex2bin(encoded_secret)))
    
    Args:
        encoded_hex_string: 網站原始碼中 $encodedSecret 的十六進制字串。
        
    Returns:
        解碼後的原始 Secret 字串。
    """
    
    # 網站提供的加密值
    # $encodedSecret = "3d3d516343746d4d6d6c315669563362"
    
    # 1. 反轉 bin2hex：hex2bin(encoded_hex_string)
    # 將十六進制字串轉換回 bytes
    binary_data = binascii.unhexlify(encoded_hex_string)
    
    # 2. 反轉 strrev：strrev(...)
    # 將 bytes 轉換為字串，然後反轉
    reversed_b64_str = binary_data.decode('utf-8')[::-1]
    
    # 3. 反轉 base64_encode：base64_decode(...)
    # 將反轉後的字串編碼為 bytes，然後進行 Base64 解碼
    decoded_bytes = base64.b64decode(reversed_b64_str.encode('utf-8'))
    
    return decoded_bytes.decode('utf-8')

# --- 範例使用 ---
# 這是 Natas 8 原始碼中 $encodedSecret 的值
encoded_secret_from_source = "3d3d516343746d4d6d6c315669563362"

# 執行解碼
original_secret = decode_natas8_secret(encoded_secret_from_source)

print(f"加密值: {encoded_secret_from_source}")
print(f"解碼後的 Secret: {original_secret}")
