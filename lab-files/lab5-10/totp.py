#!/usr/bin/env python3
"""Lab 5-11: print the current TOTP code (RFC 6238) for a Base32 secret key."""
import base64
import hashlib
import hmac
import struct
import sys
import time

secret = "".join(sys.argv[1:]).replace(" ", "").upper()
key = base64.b32decode(secret + "=" * (-len(secret) % 8))
now = int(time.time())
counter = now // 30                                   # 30-second time step
digest = hmac.new(key, struct.pack(">Q", counter), hashlib.sha1).digest()
offset = digest[-1] & 0x0F                            # dynamic truncation (RFC 4226)
code = (struct.unpack(">I", digest[offset:offset + 4])[0] & 0x7FFFFFFF) % 1_000_000
print(f"{code:06d}  (valid for another {30 - now % 30} seconds)")
