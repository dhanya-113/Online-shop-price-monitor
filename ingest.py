import glob, os, subprocess
import pandas as pd
from sqlalchemy import create_engine, text

DATA = os.path.expanduser("~/project/data")

# 1. EXTRACT: copy all CSV files from HDFS to the local folder
subprocess.run(["docker", "exec", "namenode", "bash", "-c",
                "rm -rf /data/from_hdfs && mkdir -p /data/from_hdfs && "
                "hdfs dfs -get /project/raw /data/from_hdfs/"], check=True)
files = glob.glob(f"{DATA}/from_hdfs/raw/*.csv")
df = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
print("rows read from HDFS:", len(df))

# 2. TRANSFORM: clean the data
df["price"] = pd.to_numeric(df["price"], errors="coerce")
df["reviews"] = pd.to_numeric(df["reviews"], errors="coerce")
df = df.dropna(subset=["name", "product_url"])
df = df.drop_duplicates(subset=["product_url", "scraped_at"])
df = df.astype(object).where(df.notna(), None)          # NaN -> NULL

# 3. LOAD: insert into MySQL (INSERT IGNORE skips rows that already exist)
engine = create_engine("mysql+pymysql://root:root@localhost:3306/shopdb")
with engine.begin() as con:
    for r in df.to_dict("records"):
        con.execute(text("INSERT IGNORE INTO website (name, url, currency) VALUES (:website, :website_url, :currency)"), r)
        con.execute(text("INSERT IGNORE INTO category (name) VALUES (:category)"), r)
        con.execute(text("""
            INSERT IGNORE INTO product (website_id, category_id, name, description, reviews, product_url)
            SELECT w.website_id, c.category_id, :name, :description, :reviews, :product_url
            FROM website w, category c
            WHERE w.name = :website AND c.name = :category"""), r)
        con.execute(text("""
            INSERT IGNORE INTO price (product_id, price, scraped_at)
            SELECT product_id, :price, :scraped_at FROM product WHERE product_url = :product_url"""), r)
        if r["hdfs_image"]:
            con.execute(text("""
                INSERT IGNORE INTO media (product_id, image_url, hdfs_path)
                SELECT product_id, :image_url, :hdfs_image FROM product WHERE product_url = :product_url"""), r)

with engine.connect() as con:
    for table in ["website", "category", "product", "price", "media"]:
        print(table, con.execute(text(f"SELECT COUNT(*) FROM {table}")).scalar())
