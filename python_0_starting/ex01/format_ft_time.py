#!/usr/bin/env python3.10

import datetime
import time

now = datetime.datetime.now()
seconds = time.time()

timestamp = f"{seconds:,.4f}"
scientific_format = f"{seconds:.2e}"
date = now.strftime("%b %d %Y")

print(f"Seconds since January 1, 1970: {timestamp} "
      f"or {scientific_format} in scientific notation"
      f"\n{date}")
