"""Print one session from a material file, ready to paste into a chatbot with PROMPT.md.
   /usr/bin/python3 extract_session.py ../../Unit2_material.md S3 > s3.txt      (Mac: | pbcopy  to copy)"""
import re, sys
text = open(sys.argv[1], encoding="utf-8").read()
s = sys.argv[2].upper()
m = re.search(rf"^# {s} —.*?(?=^# S\d+ —|^# 📄|\Z)", text, re.S | re.M)
sys.exit(f"{s} not found") if not m else print(m.group(0))
