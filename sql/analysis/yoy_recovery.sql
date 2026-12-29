USE PATH_ANALYSIS;
SELECT * FROM ridership;

-- Overview of annual ridership performance since 2019

SELECT year, total_ridership, prior_year_ridership, (total_ridership-prior_year_ridership) AS yoy_ridership_change,
	   ROUND((((total_ridership-prior_year_ridership)/prior_year_ridership)*100),2) AS yoy_pct_change,
       ROUND(((total_ridership / FIRST_VALUE(total_ridership) OVER(ORDER BY year))*100),2) AS pct_recovered_of_2019
FROM(
	SELECT year, total_ridership, LAG(total_ridership,1,NULL) OVER (ORDER BY year) AS prior_year_ridership
	FROM(
		SELECT YEAR(report_month) AS year, SUM(monthly_total) AS total_ridership
		FROM ridership
        WHERE MONTH(report_month)<=(
			SELECT MONTH(MAX(report_month))
            FROM ridership)
		GROUP BY YEAR(report_month)
	) AS i
) AS j
ORDER BY year;

-- Outputs:

-- 61299237 total riderships in 2026 accounting for 80.91% of 2019 riderships (remaining recovery gap is 19.09%)
-- year-over-year ridership declined for three consecutive years from 2023 to 2025
-- 2022 had the strongest growth as well as recovery percent



