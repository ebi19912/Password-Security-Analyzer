import pandas as pd

def merge_csv_files(input_filepaths, output_filepath):
  """
  این تابع چندین فایل CSV را با هم ادغام می کند، ردیف های تکراری را بر اساس ستون 'Password' حذف می کند
  و نتیجه را در یک فایل CSV جدید ذخیره می کند.

  Args:
    input_filepaths: لیستی از مسیرهای فایل های CSV ورودی
    output_filepath: مسیر فایل CSV خروجی
  """

  # یک لیست خالی برای نگهداری DataFrame ها
  dfs = []

  for filepath in input_filepaths:
    try:
      # خواندن هر فایل CSV با pandas
      df = pd.read_csv(filepath)
      
      # بررسی وجود ستون های 'Password' و 'Label'
      if not {'Password', 'Label'}.issubset(df.columns):
        print(f"Warning: File {filepath} does not have 'Password' and 'Label' columns. Skipping.")
        continue

      dfs.append(df)
    except FileNotFoundError:
      print(f"File not found: {filepath}")
    except pd.errors.ParserError:
      print(f"Error parsing file: {filepath}.  Check if it's a valid CSV.")

  if not dfs:
    print("No valid CSV files found.")
    return

  # ادغام تمام DataFrame ها
  merged_df = pd.concat(dfs, ignore_index=True)

  # حذف ردیف های تکراری بر اساس ستون 'Password'
  merged_df.drop_duplicates(subset=['Password'], keep='first', inplace=True)

  # ذخیره DataFrame نهایی در یک فایل CSV
  merged_df.to_csv(output_filepath, index=False)
  print(f"Merged CSV saved to: {output_filepath}")

# مثال استفاده
input_filepaths = [
    "7-more-passwords.csv",
    "8-more-passwords.csv",
    "38650-password-sktorrent.csv",
    "38650-username-sktorrent.csv",
    "1000000-password-seclists.csv",
    "2151220-passwords.csv",
    "cain.csv",
    "facebook-firstnames.csv",
    "indo-cities.csv",
    "labeled_passwords1.csv",
    "subdomains-10000.csv",
    "uniqpass-v16-passwords.csv",
    "us-cities.csv",
    "usernames.csv",
    "data.csv",

]
output_filepath = "merged_passwords.csv"  # مسیر فایل CSV خروجی
merge_csv_files(input_filepaths, output_filepath)