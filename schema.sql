CREATE TABLE website (
  website_id INT AUTO_INCREMENT PRIMARY KEY,
  name       VARCHAR(100) NOT NULL UNIQUE,
  url        VARCHAR(300),
  currency   CHAR(3)
);

CREATE TABLE category (
  category_id INT AUTO_INCREMENT PRIMARY KEY,
  name        VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE product (
  product_id  INT AUTO_INCREMENT PRIMARY KEY,
  website_id  INT NOT NULL,
  category_id INT NOT NULL,
  name        VARCHAR(300) NOT NULL,
  description TEXT,
  reviews     INT,
  product_url VARCHAR(500) NOT NULL UNIQUE,
  FOREIGN KEY (website_id)  REFERENCES website(website_id),
  FOREIGN KEY (category_id) REFERENCES category(category_id)
);

CREATE TABLE price (
  price_id   INT AUTO_INCREMENT PRIMARY KEY,
  product_id INT NOT NULL,
  price      DECIMAL(10,2),
  scraped_at DATETIME NOT NULL,
  UNIQUE (product_id, scraped_at),
  FOREIGN KEY (product_id) REFERENCES product(product_id)
);

CREATE TABLE media (
  media_id   INT AUTO_INCREMENT PRIMARY KEY,
  product_id INT NOT NULL,
  image_url  VARCHAR(500),
  hdfs_path  VARCHAR(300) NOT NULL,
  UNIQUE (product_id, hdfs_path),
  FOREIGN KEY (product_id) REFERENCES product(product_id)
);
