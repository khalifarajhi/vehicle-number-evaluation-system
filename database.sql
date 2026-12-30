CREATE TABLE plate_categories (
  id INTEGER PRIMARY KEY,
  category_name TEXT,
  digits INTEGER,
  base_price INTEGER
);
INSERT INTO plate_categories VALUES
(1,'أحادي',1,25000),(2,'ثنائي',2,9000),(3,'ثلاثي',3,2500),
(4,'رباعي',4,700),(5,'خماسي',5,180);
CREATE TABLE evaluations (
  id INTEGER PRIMARY KEY,
  plate_number TEXT,
  category_name TEXT,
  estimated_low INTEGER,
  estimated_high INTEGER
);
