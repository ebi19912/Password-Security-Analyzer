import csv

def label_password(password):
  """
  این تابع یک رمز عبور را به عنوان ورودی دریافت می کند و آن را برچسب گذاری می کند.

  Args:
    password: رمز عبور

  Returns:
    یک عدد صحیح که نشان دهنده برچسب رمز عبور است.
    0: ضعیف
    1: متوسط
    2: قوی
  """
  if len(password) < 8:
    return 0

  has_lowercase = False
  has_uppercase = False
  has_digit = False
  has_symbol = False

  for char in password:
    if 'a' <= char <= 'z':
      has_lowercase = True
    elif 'A' <= char <= 'Z':
      has_uppercase = True
    elif '0' <= char <= '9':
      has_digit = True
    elif char in "!@#$%^&*()_+-=[]{}|;':\",./<>?":
      has_symbol = True

  if has_lowercase and has_uppercase and has_digit and has_symbol:
    # بررسی عدم تکرار حروف
    for i in range(len(password) - 1):
      if password[i] == password[i+1]:
        return 1 # اگر حروف تکراری داشت قوی نیست
    return 2
  elif (has_lowercase and not has_uppercase and not has_digit and not has_symbol) or \
       (not has_lowercase and has_uppercase and not has_digit and not has_symbol) or \
       (not has_lowercase and not has_uppercase and has_digit and not has_symbol) or \
       (not has_lowercase and not has_uppercase and not has_digit and has_symbol):
    return 0
  else:
    return 1

def process_passwords(input_filepath, output_filepath):
  """
  این تابع یک فایل متنی شامل رمزهای عبور را می خواند، آنها را برچسب گذاری می کند
  و در یک فایل CSV ذخیره می کند.

  Args:
    input_filepath: مسیر فایل متنی ورودی
    output_filepath: مسیر فایل CSV خروجی
  """
  try:
    with open(input_filepath, 'r') as infile, open(output_filepath, 'w', newline='') as outfile:
      reader = csv.reader(infile)
      writer = csv.writer(outfile)

      # نوشتن سر ستون ها
      writer.writerow(['Password', 'Label'])

      for row in reader:
        password = row[0].strip() # از اولین المان هر سطر فایل ورودی استفاده میکند
        label = label_password(password)
        writer.writerow([password, label])

  except FileNotFoundError:
    print(f"File not found: {input_filepath}")

# مثال استفاده
input_filepath = "usernames.txt"  # مسیر فایل متنی ورودی خود را اینجا قرار دهید
output_filepath = "usernames.csv"  # مسیر فایل CSV خروجی خود را اینجا قرار دهید
process_passwords(input_filepath, output_filepath)