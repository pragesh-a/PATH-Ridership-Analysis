-- Station-level Analysis

-- Is the recovery distributed evenly between the stations?

SELECT k.station, k.state, k.`2026`, k.`2019`, ridership_change, pct_change, pct_recovered,
	   ROUND(((ridership_change / SUM(ridership_change) OVER())*100),2) AS contribution_to_overall_missing
FROM(
SELECT j.station, j.state, j.`2026`, j.`2019`, (`2026`-`2019`) AS ridership_change, 
	   ROUND((((`2026`-`2019`)/`2019`)*100),2) AS pct_change,
       ROUND(((`2026`/`2019`)*100),2) AS pct_recovered
FROM(
	SELECT i.station, i.state, i.year, total AS `2026`, LAG(total,1,NULL) OVER (PARTITION BY i.station ORDER BY i.year) AS `2019`
	FROM(
		SELECT s.station, s.state, YEAR(r.report_month) AS year, SUM(r.monthly_total) AS total
		FROM ridership AS r
		LEFT JOIN stations AS s
		ON r.station_id=s.station_id
		WHERE YEAR(r.report_month) in (2019,2026) AND 
			  MONTH(r.report_month)<= (SELECT MONTH(MAX(report_month)) FROM ridership)
		GROUP BY s.station, YEAR(r.report_month)
		ORDER BY s.station
	) AS i
) AS j
WHERE `2019` IS NOT NULL
ORDER BY pct_recovered DESC
) AS k
ORDER BY contribution_to_overall_missing DESC;

# total ridership_change matches with total system gap from yoy_recovery.sql
# almost made the error of sorting by station name in the lag window function (it showed growth in the Grove Street)

-- Most busy stations throughout 2019-2026
SELECT s.station,s.state, SUM(r.monthly_total) AS total
FROM ridership AS r
LEFT JOIN stations AS s
ON r.station_id=s.station_id
GROUP BY s.station_id
ORDER BY total DESC;

-- Busiest station (WTC)'s traffic volume trend
SELECT s.station, s.state, YEAR(r.report_month) as year, SUM(r.monthly_total) AS total
FROM ridership AS r
LEFT JOIN stations AS s
ON r.station_id=s.station_id
WHERE s.station='Journal Square' AND 
	  MONTH(r.report_month)<= (SELECT MONTH(MAX(report_month)) FROM ridership)
GROUP BY s.station, YEAR(r.report_month) 
ORDER BY total DESC;

-- Ouputs:

-- Three stations were responsible for half of the total ridership shortfall.
-- Newark (18.63%), 33rd Street(18.14%), and WTC(13.69%) contributed the most resulting in approximately 7.3 million fewer rides.
-- No station in 2026 saw increase in ridership from 2019. Journal Square came the closest with 99.86% recovery rate.
-- WTC ranked fourth in recovery rate yet contributed the third most share in overall gaps.
-- Newark and Journal Square ranked first and last repectively despite having similar ridership records in 2019. What happen in 2026?

        
