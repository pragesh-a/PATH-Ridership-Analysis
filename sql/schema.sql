CREATE DATABASE IF NOT EXISTS PATH_ANALYSIS;
USE PATH_ANALYSIS;

CREATE TABLE stations(
station_id INT AUTO_INCREMENT,
station VARCHAR(50) UNIQUE NOT NULL,
state CHAR(2) NOT NULL,
PRIMARY KEY (station_id)
);

CREATE TABLE calendar(
report_month DATE,
weekdays TINYINT UNSIGNED NOT NULL,
saturdays TINYINT UNSIGNED NOT NULL,
sundays TINYINT UNSIGNED NOT NULL,
holidays TINYINT UNSIGNED NOT NULL,
PRIMARY KEY (report_month)
);

CREATE TABLE ridership(
station_id INT,
report_month DATE,
monthly_total INT UNSIGNED NOT NULL,
avg_weekday INT UNSIGNED NOT NULL,
avg_sat INT UNSIGNED NOT NULL,
avg_sun INT UNSIGNED NOT NULL,
avg_holiday INT UNSIGNED NOT NULL,
avg_daily INT UNSIGNED NOT NULL,
total_weekday INT UNSIGNED NOT NULL,
total_sat INT UNSIGNED NOT NULL,
total_sun INT UNSIGNED NOT NULL,
total_holiday INT UNSIGNED NOT NULL,
PRIMARY KEY (station_id, report_month),
FOREIGN KEY (report_month) REFERENCES calendar(report_month) ON DELETE RESTRICT,
FOREIGN KEY (station_id) REFERENCES stations(station_id) ON DELETE RESTRICT
);

DESCRIBE ridership;

SELECT COUNT(*) FROM ridership;