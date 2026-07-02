import matplotlib.pyplot as plt
from wordcloud import WordCloud, STOPWORDS
import re
import os

def clean_text(text):
    """
    متن را با حذف کاراکترهای ویژه و اعداد پیش‌پردازش می‌کند.
    """
    # حذف تمام کاراکترها به جز حروف الفبا و فاصله‌ها
    text = re.sub(r'[^A-Za-z\s]', '', text)
    return text.lower()

def generate_word_cloud(text_file, output_image='wordcloud_output.png'):
    """
    متن را می‌خواند، کلمات کلیدی را استخراج کرده و ابر کلمات را می‌سازد.
    """
    if not os.path.exists(text_file):
        print(f"❌ Error: The file '{text_file}' was not found.")
        return

    try:
        # خواندن فایل متنی
        with open(text_file, 'r', encoding='utf-8') as file:
            text = file.read()

        print("⏳ Cleaning text and removing stop-words...")
        cleaned_text = clean_text(text)

        # تنظیم کلمات توقف (Stopwords) برای حذف از تصویر
        stopwords = set(STOPWORDS)
        # می‌توانید کلمات دلخواه خود را به لیست کلمات حذفی اضافه کنید
        stopwords.update(["will", "said", "one", "also", "may"])

        print("🎨 Generating the Word Cloud...")
        # تنظیمات گرافیکی ابر کلمات
        wordcloud = WordCloud(
            width=1000,
            height=500,
            background_color='white',
            stopwords=stopwords,
            colormap='viridis', # می‌توانید تم رنگی را تغییر دهید مثلا: 'plasma', 'inferno', 'magma'
            max_words=200,
            contour_width=3,
            contour_color='steelblue'
        ).generate(cleaned_text)

        # رسم و ذخیره تصویر
        plt.figure(figsize=(15, 8))
        plt.imshow(wordcloud, interpolation='bilinear')
        plt.axis('off') # حذف محورهای مختصات
        plt.tight_layout(pad=0)

        plt.savefig(output_image, format='png', dpi=300)
        print(f"✅ Success! Word cloud saved as '{output_image}'.")

    except Exception as e:
        print(f"❌ An error occurred: {e}")

if __name__ == "__main__":
    # در اینجا نام فایل متنی طولانی خود را وارد کنید
    input_file = 'sample.txt'
    generate_word_cloud(input_file)
