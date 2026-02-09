# Olist E-Commerce Business Analysis

## Project Overview
This project analyzes 100k+ orders from the Olist marketplace in Brazil (2016-2018). By transforming raw CSV data into a relational SQLite database and utilizing a Master View for complex joins, we extracted key performance indicators (KPIs) regarding revenue growth, logistics efficiency, and customer retention.

### 1. Revenue & Growth Trends

The marketplace saw massive growth throughout 2017, with a peak driven by seasonal events. In November 2017, Olist recorded the highest monthly revenue ($1,008,233.72), nearly double the previous month. This is likely due to the Black Friday yearly event.

In 2018, after peaking again in May ($1,006,140), revenue began a slight downward trend. August 2018 ($864,111) represents the lowest revenue month of the second half of 2018, marking a 3.15% decline from July.

![MoM Growth](results/viz_mom_growth.png)

The Average Order Value (AOV) has remained consistently stable between $135 and $155. This confirms that Olist’s growth is volume-led (more orders) rather than value-led (higher spend per order).

![Revenue Trends](results/viz_revenue_aov.png)

### 2. Logistics & Customer Satisfaction

Analysis shows a critical correlation between delivery speed and customer review scores. 5-star reviews are associated with deliveries arriving 12.69 days early on average. Meanwhile 1-star reviews arrive only 3.36 days early on average.

As the "early delivery" window shrinks, review scores drops star-by-star, this review pattern is what keeps 1-star reviews occurring even when items were technically "on time"

To maintain high ratings (above 3-star), the logistics chain should target a minimum "10-day early" buffer.

![Delivery Buffer vs Reviews](results/viz_delay_vs_review.png)

### 3. Regional Performance (OTDR)

The On-Time Delivery Rate (OTDR) varies significantly by state, revealing geographic infrastructure gaps.

São Paulo (SP) handles the highest volume (40k+ shipments) with a high OTDR of 94.1%. This is expected since SP is the biggest city in Brazil.

However, Alagoas (AL) and Maranhão (MA) show the lowest OTDR (76% and 80%), indicating high friction in the North-Northeast corridors.

![Regional OTDR](results/viz_logistics_performance.png)

### 4. Retention & Category Health

The marketplace struggles with customer loyalty, with an overall Repeat Purchase Rate of 3.12%, this means that the vast majority of customers are one-time shoppers.

Certain more niche categories show significantly higher loyalty, such as Home Comfort (30.43%) and Signaling and Security (25.18%). However, high-volume categories like Bed, Bath & Table have higher churn rates, indicating they are treated as commodity purchases.

![Top 10 Retention Categories](results/viz_category_retention.png)

## Final Recommendations

- Focus marketing efforts and provide subsidized promotions on high-retention categories (Home Comfort and Security) to capitalize on their natural retention pattern.
- Prioritize carrier improvements in AL (Alagoas) and MA (Maranhao) to bring their on-time rates closer to the 90%+ national average.
- Since satisfaction drops as the "early delivery" window closes, Olist should revise estimated delivery dates in the Northeast to manage expectations better and protect review scores.
- Increase marketing effort for the upcoming November 2018 to repeat November 2017 Black Friday success.