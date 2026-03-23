CREATE TABLE categories(
	id int primary key NOT NULL,
	name varchar(80) NULL
);

CREATE TABLE creators(
	id int primary key NOT NULL,
	name varchar(80) NULL
);

CREATE TABLE deliveries(
	id int primary key NOT NULL,
	post_code int NULL,
	city varchar(80) NULL,
	street varchar(80) NULL,
	building varchar(80) NULL
);

CREATE TABLE producers(
	id int primary key NOT NULL,
	name varchar(80) NULL
);

CREATE TABLE roles(
	id int primary key NOT NULL,
	name varchar(80) NULL
);


CREATE TABLE statuses(
	id int primary key NOT NULL,
	name varchar(80) NULL
);


CREATE TABLE units(
	id int primary key NOT NULL,
	name varchar(30) NULL
);


CREATE TABLE products(
	article varchar(20) primary key NOT NULL,
	name varchar(80) NULL,
	unit_id int NULL,
	price int NULL,
	producer_id int NULL,
	creator_id int NULL,
	category_id int NULL,
	discount int NULL,
	count int NULL,
	description text NULL,
	photo varchar(80) NULL, 

	FOREIGN KEY (unit_id) REFERENCES units(id),
	FOREIGN KEY (creator_id) REFERENCES creatores(id),
	FOREIGN KEY (producer_id) REFERENCES producers(id),
	FOREIGN KEY (category_id) REFERENCES categories(id)
);


CREATE TABLE users(
	id int primary key NOT NULL,
	fio varchar(90) NULL,
	role_id int NULL,
	login varchar(80) NULL,
	password varchar(90) NULL,

	FOREIGN KEY (role_id) REFERENCES roles(id)
);

CREATE TABLE orders(
	id int primary key NOT NULL,
	create_date date NULL,
	delivery_date date NULL,
	delivery_id int NULL,
	customer_id int NULL,
	code int NULL,
	status_id int NULL,

	FOREIGN KEY (delivery_id) REFERENCES deliveries(id),
	FOREIGN KEY (customer_id) REFERENCES users(id)
);


CREATE TABLE order_product(
	id int primary key NOT NULL,
	order_id int NULL,
	product_id varchar(20) NULL,
	count int NULL,

	FOREIGN KEY (order_id) REFERENCES orders(id),
	FOREIGN KEY (product_id) REFERENCES products(id)
);

INSERT INTO  producers (id,name) VALUES (1, 'Kari');
INSERT INTO  producers (id,name) VALUES (2, 'Обувь для вас');
 
INSERT INTO  creators(id,name) VALUES(1,'Kari');
INSERT INTO  creators(id,name) VALUES(2,'MarcoTozzi');
INSERT INTO  creators(id,name) VALUES(3,'Рос');
INSERT INTO  creators(id,name) VALUES(4,'Rieker');
INSERT INTO  creators(id,name) VALUES(5,'AlessioNesca');
INSERT INTO  creators(id,name) VALUES(6,'CROSBY');

INSERT INTO  categories(id,name) VALUES(1,'Женская обувь');
INSERT INTO  categories(id,name) VALUES(2,'Мужская обувь');

INSERT INTO  units(id,name) VALUES(1,'шт.');

INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('B320R5','Туфли',1,4300,1,4,1,2,6,'ТуфлиRiekerженскиедемисезонные,размер41,цветкоричневый','9.jpg');
INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('B431R5','Ботинки',1,2700,2,4,2,2,5,'Мужскиекожаныеботинки/мужскиеботинки','');
INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('C436G5','Ботинки',1,10200,1,5,1,15,9,'Ботинкиженские,AR,размер40','');
INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('D268G5','Туфли',1,4399,2,4,1,3,12,'ТуфлиRiekerженскиедемисезонные,размер36,цветкоричневый','');
INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('D329H3','Полуботинки',1,1890,2,5,1,4,4,'ПолуботинкиAlessioNescaженские3-30797-47,размер37,цвет:бордовый','8.jpg');
INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('D364R4','Туфли',1,12400,1,1,1,16,5,'ТуфлиLuizaBellyженскиеKate-lazoчерныеизнатуральнойзамши','');
INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('D572U8','Кроссовки',1,4100,2,3,2,3,6,'129615-4Кроссовкимужские','6.jpg');
INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('E482R4','Полуботинки',1,1800,1,1,1,2,14,'ПолуботинкиkariженскиеMYZ20S-149,размер41,цвет:черный','');
INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('F427R5','Ботинки',1,11800,2,4,1,15,11,'БотинкинамолниисдекоративнойпряжкойFRAU','');
INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('F572H7','Туфли',1,2700,1,2,1,2,14,'ТуфлиMarcoTozziженскиелетние,размер39,цветчерный','7.jpg');
INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('F635R4','Ботинки',1,3244,2,2,1,2,13,'БотинкиMarcoTozziженскиедемисезонные,размер39,цветбежевый','2.jpg');
INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('G432E4','Туфли',1,2800,1,1,1,3,15,'ТуфлиkariженскиеTR-YR-413017,размер37,цвет:черный','10.jpg');
INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('G531F4','Ботинки',1,6600,1,1,1,12,9,'БотинкиженскиезимниеROMERарт.893167-01Черный','');
INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('G783F5','Ботинки',1,5900,1,3,2,2,8,'МужскиеботинкиРос-Обувь кожаныеснатуральныммехом','4.jpg');
INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('H535R5','Ботинки',1,2300,2,4,1,2,7,'ЖенскиеБотинкидемисезонные','');
INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('H782T5','Туфли',1,4499,1,1,2,4,5,'ТуфлиkariмужскиеклассикаMYZ21AW-450A,размер43,цвет:черный','3.jpg');
INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('J384T6','Ботинки',1,3800,2,4,2,2,16,'B3430/14ПолуботинкимужскиеRieker','5.jpg');
INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('J542F5','Тапочки',1,500,1,1,2,13,0,'ТапочкимужскиеАрт.70701-55-67синр.41','');
INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('K345R4','Полуботинки',1,2100,2,6,2,2,3,'407700/01-02ПолуботинкимужскиеCROSBY','');
INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('K358H6','Тапочки',1,599,1,4,2,20,2,'Тапочкимужскиесинр.41','');
INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('L754R4','Полуботинки',1,1700,1,1,1,2,7,'ПолуботинкиkariженскиеWB2020SS-26,размер38,цвет:черный','');
INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('M542T5','Кроссовки',1,2800,2,4,2,18,3,'КроссовкимужскиеTOFA','');
INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('N457T5','Полуботинки',1,4600,1,6,1,3,13,'ПолуботинкиБотинкичерныезимние,мех','');
INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('O754F4','Туфли',1,5400,2,4,1,4,18,'ТуфлиженскиедемисезонныеRiekerартикул55073-68/37','');
INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('P764G4','Туфли',1,6800,1,6,1,15,15,'Туфлиженские,AR,размер38','');
INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('S213E3','Полуботинки',1,2156,2,6,2,3,6,'407700/01-01ПолуботинкимужскиеCROSBY','');
INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('S326R5','Тапочки',1,9900,2,6,2,17,15,'Мужскиекожаныетапочки"ПрофильС.Дали" ','');
INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('S634B5','Кеды',1,5500,2,6,2,3,0,'КедыCapriceмужскиедемисезонные,размер42,цветчерный','');
INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('T324F5','Сапоги',1,4699,1,6,1,2,5,'СапогизамшаЦвет:синий','');
INSERT INTO  products(article,name,unit_id,price,producer_id,creator_id,category_id,discount,count,description,photo) VALUES('А112Т4','Ботинки',1,4990,1,1,1,3,6,'ЖенскиеБотинкидемисезонныеkari','1.jpg');

INSERT INTO  roles(id,name) VALUES(1,'Администратор');
INSERT INTO  roles(id,name) VALUES(2,'Менеджер');
INSERT INTO  roles(id,name) VALUES(3,'Авторизированныйклиент');

INSERT INTO  users(id,fio,role_id,login,password) VALUES(1,'Никифорова Весения Николаевна',1,'94d5ous@gmail.com','uzWC67');
INSERT INTO  users(id,fio,role_id,login,password) VALUES(2,'Сазонов Руслан Германович',1,'uth4iz@mail.com','2L6KZG');
INSERT INTO  users(id,fio,role_id,login,password) VALUES(3,'Одинцов Серафим Артёмович',1,'yzls62@outlook.com','JlFRCZ');
INSERT INTO  users(id,fio,role_id,login,password) VALUES(4,'Степанов Михаил Артёмович',2,'1diph5e@tutanota.com','8ntwUp');
INSERT INTO  users(id,fio,role_id,login,password) VALUES(5,'Ворсин Петр Евгеньевич',2,'tjde7c@yahoo.com','YOyhfR');
INSERT INTO  users(id,fio,role_id,login,password) VALUES(6,'Старикова Елена Павловна',2,'wpmrc3do@tutanota.com','RSbvHv');
INSERT INTO  users(id,fio,role_id,login,password) VALUES(7,'Михайлюк Анна Вячеславовна',3,'5d4zbu@tutanota.com','rwVDh9');
INSERT INTO  users(id,fio,role_id,login,password) VALUES(8,'Ситдикова Елена Анатольевна',3,'ptec8ym@yahoo.com','LdNyos');
INSERT INTO  users(id,fio,role_id,login,password) VALUES(9,'Ворсин Петр Евгеньевич',3,'1qz4kw@mail.com','gynQMT');
INSERT INTO  users(id,fio,role_id,login,password) VALUES(10,'Старикова Елена Павловна',3,'4np6se@mail.com','AtnDjr');

INSERT INTO  statuses(id,name) VALUES(1,'Завершен');
INSERT INTO  statuses(id,name) VALUES(2,'Новый');

INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(1,420151,'Лесной','Вишневая','32');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(2,125061,'Лесной','Подгорная','8');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(3,630370,'Лесной','Шоссейная','24');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(4,400562,'Лесной','Зеленая','32');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(5,614510,'Лесной','Маяковского','47');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(6,410542,'Лесной','Светлая','46');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(7,620839,'Лесной','Цветочная','8');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(8,443890,'Лесной','Коммунистическая','1');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(9,603379,'Лесной','Спортивная','46');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(10,603721,'Лесной','Гоголя','41');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(11,410172,'Лесной','Северная','13');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(12,614611,'Лесной','Молодежная','50');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(13,454311,'Лесной','Новая','19');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(14,660007,'Лесной','Октябрьская','19');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(15,603036,'Лесной','Садовая','4');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(16,394060,'Лесной','Фрунзе','43');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(17,410661,'Лесной','Школьная','50');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(18,625590,'Лесной','Коммунистическая','20');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(19,625683,'Лесной','Марта','8');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(20,450983,'Лесной','Комсомольская','26');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(21,394782,'Лесной','Чехова','3');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(22,603002,'Лесной','Дзержинского','28');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(23,450558,'Лесной','Набережная','30');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(24,344288,'Лесной','Чехова','1');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(25,614164,'Лесной','Степная','30');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(26,394242,'Лесной','Коммунистическая','43');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(27,660540,'Лесной','Солнечная','25');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(28,125837,'Лесной','Шоссейная','40');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(29,125703,'Лесной','Партизанская','49');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(30,625283,'Лесной','Победы','46');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(31,614753,'Лесной','Полевая','35');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(32,426030,'Лесной','Маяковского','44');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(33,450375,'Лесной','Клубная','44');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(34,625560,'Лесной','Некрасова','12');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(35,630201,'Лесной','Комсомольская','17');
INSERT INTO  deliveries(id,post_code,city,street,building) VALUES(36,190949,'Лесной','Мичурина','26');

INSERT INTO  orders(id,create_date,delivery_date,delivery_id,customer_id,code,status_id) VALUES(1,CAST('2025-02-27' AS Date),CAST('2025-04-20' AS Date),1,4,901,1);
INSERT INTO  orders(id,create_date,delivery_date,delivery_id,customer_id,code,status_id) VALUES(2,CAST('2022-09-28' AS Date),CAST('2025-04-21' AS Date),11,1,902,1);
INSERT INTO  orders(id,create_date,delivery_date,delivery_id,customer_id,code,status_id) VALUES(3,CAST('2025-03-21' AS Date),CAST('2025-04-22' AS Date),2,2,903,1);
INSERT INTO  orders(id,create_date,delivery_date,delivery_id,customer_id,code,status_id) VALUES(4,CAST('2025-02-20' AS Date),CAST('2025-04-23' AS Date),11,3,904,1);
INSERT INTO  orders(id,create_date,delivery_date,delivery_id,customer_id,code,status_id) VALUES(5,CAST('2025-03-17' AS Date),CAST('2025-04-24' AS Date),2,4,905,1);
INSERT INTO  orders(id,create_date,delivery_date,delivery_id,customer_id,code,status_id) VALUES(6,CAST('2025-03-01' AS Date),CAST('2025-04-25' AS Date),15,1,906,1);
INSERT INTO  orders(id,create_date,delivery_date,delivery_id,customer_id,code,status_id) VALUES(7,CAST('2025-01-30' AS Date),CAST('2025-04-26' AS Date),3,2,907,1);
INSERT INTO  orders(id,create_date,delivery_date,delivery_id,customer_id,code,status_id) VALUES(8,CAST('2025-03-31' AS Date),CAST('2025-04-27' AS Date),19,3,908,2);
INSERT INTO  orders(id,create_date,delivery_date,delivery_id,customer_id,code,status_id) VALUES(9,CAST('2025-04-02' AS Date),CAST('2025-04-28' AS Date),5,4,909,2);
INSERT INTO  orders(id,create_date,delivery_date,delivery_id,customer_id,code,status_id) VALUES(10,CAST('2025-04-03' AS Date),CAST('2025-04-29' AS Date),19,4,910,2);

INSERT INTO  order_product(id,order_id,product_id,count) VALUES(1,1,'А112Т4',2);
INSERT INTO  order_product(id,order_id,product_id,count) VALUES(2,2,'H782T5',1);
INSERT INTO  order_product(id,order_id,product_id,count) VALUES(3,3,'J384T6',10);
INSERT INTO  order_product(id,order_id,product_id,count) VALUES(4,4,'F572H7',5);
INSERT INTO  order_product(id,order_id,product_id,count) VALUES(5,5,'А112Т4',2);
INSERT INTO  order_product(id,order_id,product_id,count) VALUES(6,6,'H782T5',1);
INSERT INTO  order_product(id,order_id,product_id,count) VALUES(7,7,'J384T6',10);
INSERT INTO  order_product(id,order_id,product_id,count) VALUES(8,8,'F572H7',5);
INSERT INTO  order_product(id,order_id,product_id,count) VALUES(9,9,'B320R5',5);
INSERT INTO  order_product(id,order_id,product_id,count) VALUES(10,10,'S213E3',5);
INSERT INTO  order_product(id,order_id,product_id,count) VALUES(11,1,'F635R4',2);
INSERT INTO  order_product(id,order_id,product_id,count) VALUES(12,2,'G783F5',1);
INSERT INTO  order_product(id,order_id,product_id,count) VALUES(13,3,'D572U8',10);
INSERT INTO  order_product(id,order_id,product_id,count) VALUES(14,4,'D329H3',4);
INSERT INTO  order_product(id,order_id,product_id,count) VALUES(15,5,'F635R4',2);
INSERT INTO  order_product(id,order_id,product_id,count) VALUES(16,6,'G783F5',1);
INSERT INTO  order_product(id,order_id,product_id,count) VALUES(17,7,'D572U8',10);
INSERT INTO  order_product(id,order_id,product_id,count) VALUES(18,8,'D329H3',4);
INSERT INTO  order_product(id,order_id,product_id,count) VALUES(19,9,'G432E4',1);
INSERT INTO  order_product(id,order_id,product_id,count) VALUES(20,10,'E482R4',5);



