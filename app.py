import streamlit as st
import pandas as pd
import requests
from bs4 import BeautifulSoup

st.set_page_config(page_title="Dynamic Web Scraper", layout="wide")

st.title("🌐 Dynamic Web Scraper with Visualization")

# 🔹 User Input
url = st.text_input("Enter Website URL")
tag = st.text_input("Enter HTML Tag (e.g., h2, span, p)")
class_name = st.text_input("Enter Class Name (optional)")

# 🔹 Scrape Button
if st.button("Scrape Data"):

    if url and tag:
        headers = {"User-Agent": "Mozilla/5.0"}

        try:
            response = requests.get(url, headers=headers)
            soup = BeautifulSoup(response.text, "html.parser")

            # Handle class optional
            if class_name:
                elements = soup.find_all(tag, class_=class_name)
            else:
                elements = soup.find_all(tag)

            # Extract text
            data = [el.text.strip() for el in elements if el.text.strip()]

            if data:
                df = pd.DataFrame({"Scraped Data": data})

                # 📊 Show Table
                st.subheader("📋 Scraped Data")
                st.dataframe(df)

                # 📈 Visualization
                st.subheader("📊 Top Occurrences")

                count_data = df["Scraped Data"].value_counts().head(10)

                st.bar_chart(count_data)

                # 💾 Save CSV
                df.to_csv("data.csv", index=False)

                st.success(f"✅ Scraped {len(data)} items")

            else:
                st.warning("⚠️ No data found. Try different tag/class.")

        except Exception as e:
            st.error(f"❌ Error: {e}")

    else:
        st.warning("⚠️ Please enter URL and Tag")