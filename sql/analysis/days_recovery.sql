-- Travel Patterns (Average Weekdays vs Average Weekends)

SELECT k.year, k.wt_weekday_avg, k.wt_weekend_avg, 
	   ROUND(((wt_weekday_avg / FIRST_VALUE(wt_weekday_avg) OVER (ORDER BY k.year))*100),2) AS weekday_rec_pct,
	   ROUND(((wt_weekend_avg / FIRST_VALUE(wt_weekend_avg) OVER (ORDER BY k.year))*100),2) As weekend_rec_pct
FROM(
	SELECT YEAR(j.report_month) AS year, ((SUM(j.weekday_ridership) / SUM(j.weekdays))) AS wt_weekday_avg,
		   ((SUM(weekend_ridership) / SUM(weekend))) AS wt_weekend_avg
	FROM(
		SELECT i.report_month, SUM(i.total_weekday) AS weekday_ridership, MIN(weekdays) AS weekdays,
			   SUM(i.total_weekend) AS weekend_ridership, MIN(weekend) AS weekend
		FROM(
			SELECT r.report_month, total_weekday, weekdays, (total_sat+total_sun) As total_weekend, (saturdays+sundays) as weekend
			FROM ridership AS r
			LEFT JOIN calendar AS c
			ON r.report_month=c.report_month
			WHERE MONTH(r.report_month)<= (SELECT MONTH(MAX(report_month)) FROM ridership)
		) AS i
		GROUP BY report_month
	) AS j
	GROUP BY YEAR(j.report_month)
	ORDER BY YEAR(j.report_month)
) AS k
ORDER BY weekday_rec_pct DESC;

# weekdays and weekends were not duplicated for riderships across stations but having same month
# weekdays and weekends were then added across different months witin the same year while performing group by YEAR(report_month)
# the use of MIN() function in the subqueries is jsut to hold the constant. We could have used MAX() too.alter

-- Outputs:

-- avg weekend ridership has recovered faster than avg weekdays
-- avg weekend ridership even exceeded pre-pandemic numbers for 2025 and 2026 while avg_weekday ridership is still recovering
-- widest recovery gap between weekdays and weekends in 2026
-- hybrid work arrangements could be one major contributor to low weekday ridership recovery (hypothesis)


