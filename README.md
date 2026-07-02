# ☁️ Word Cloud Generator & Keyword Extractor

![Word Cloud Example](wordcloud_output.png)

## 📖 Overview
This project focuses on **Text Preprocessing** and **Data Visualization**. It reads a raw, long text document (such as a book, news article, or essay), cleans the data by removing punctuation and stop-words, and extracts the most frequently used keywords. 

The final output is a stunning, high-resolution Word Cloud image, providing a quick visual summary of the text's core topics.

## ✨ Features
* **Text Preprocessing:** Cleans raw text using Regular Expressions (RegEx) to remove numbers and special characters.
* **Stop-words Removal:** Filters out common and uninformative words (e.g., "the", "is", "in") using predefined and customizable lists.
* **Customizable Visualization:** Generates colorful and attractive word clouds using `matplotlib` and `wordcloud` libraries.
* **High-Resolution Output:** Saves the final visualization in standard formats (PNG) with 300 DPI for professional use.

## 🛠️ Technologies Used
* **Python 3.x**
* `wordcloud` (Core generation)
* `matplotlib` (Plotting and rendering)
* `Pillow` (Image processing)

## 🚀 Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR-USERNAME/word-cloud-generator.git](https://github.com/YOUR-USERNAME/word-cloud-generator.git)
   cd word-cloud-generator
