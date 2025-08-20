import base64
import datetime

# Base64-encoded string
base64_timestamp = "MTYwMjAxMTM="

# Decode the base64 string and convert it to ASCII
timestamp_ascii = base64.b64decode(base64_timestamp).decode('utf-8')
print(timestamp_ascii)
# Convert ASCII timestamp to a datetime object
timestamp_datetime = datetime.datetime.strptime(timestamp_ascii, "%Y%m%d%H%M")

# Print the timestamp
print(timestamp_datetime)
