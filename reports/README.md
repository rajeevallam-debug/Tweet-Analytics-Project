# Reports
Tweet Performance Analysis: Project Report

Data period: 1 June to 19 October 2020 | Tools: Excel, Python, Power BI

Objective

The objective of this project is to analyse tweet performance between June and October 2020 and identify which content types, posting days and formats generate the most clicks, app opens and engagement. The project aims to:

Compare click behaviour across content categories (Task 1).
Compare engagement for tweets with and without app opens (Task 2).
Find the best days for media posts (Task 3).
Understand how replies, retweets and likes changed from June to August (Task 4).
Track whether media tweets outperform non-media tweets each month (Task 5).
Explain why the top weekday tweets performed best (Task 6).

The results are presented in six Power BI dashboards, with recommendations to improve future content.

1. Introduction

This project analyses 1,166 tweets posted between 1 June and 19 October 2020 to find which content, timing and formats drive clicks, app opens and engagement. Six Power BI dashboards were built from a dataset cleaned in Excel and Python.

2. Data and assumptions
The original file had 1,181 tweets. 15 rows with invalid dates were removed.
Times are in UTC. Business hours are 09:00 to 16:59, and weekdays are Monday to Friday (Tasks 2 and 6). Task 3 uses all seven days.
A tweet counts as media if its media views or media engagements are above 0. No links were found in the tweet text, and there is no user profile column.
Where class definitions overlap, the first matching rule is applied.
3. Key findings

Task 1: Clicks by content category
Only two of the five categories exist. Hashtag tweets (731) have a 0.80% click-through rate and are Traffic Driven, with 56.8% of clicks from URLs. Mixed Content tweets (435) have a 0.50% rate and are classed as Profile Interest and Low Click Efficiency.

Task 2: App opens
Only 2 of 475 weekday business-hour tweets had app opens. Their average engagement rate was 3.56% against 3.35%, which is too few tweets to draw a conclusion.

Task 3: Media by day (Q3 2020)
Friday leads with 52,642 views and a 90.7% rate, but one tweet on 10 July supplied 46,489 of those views. Monday has a 65.3% rate. Without that tweet, Monday and Wednesday are the Strong Media Days.

Task 4: Replies, retweets and likes
Likes made up 79% to 87% of interactions each month. July peaked because of one tweet with 2,704 interactions. The retweet share fell from 7.1% to 4.5%. 54.8% of tweets were Popularity Driven and 40.9% were Low Interaction.

Task 5: Monthly trend
Media tweets beat non-media tweets in all five months (5.15% against 2.74% on average). October was strongest (3.86%) and June weakest (3.46%). There was no Engagement Decline Alert.

Task 6: Top 10 tweets
The top tweet earned 2,704 interactions, a 34.53% engagement rate and 156,685 impressions. Rank 2 (163 interactions) had a below-average rate of 3.25%. Rank 3 (104 interactions) had a 15.81% rate. Eight of the top 10 included media.

4. Recommendations
Include media in most tweets, and add a clear call-to-action when the goal is app opens.
Schedule key media posts on Mondays, and test Wednesday and Friday.
Use Hashtag tweets for traffic and hashtag visibility, and Mixed Content tweets for profile growth.
Study the 10 July tweet to see whether its success can be repeated.
Encourage retweets and replies, since likes account for most interactions.
5. Limitations
The data covers about five months, and October is incomplete.
There are only two content categories and no user profile data.
App-open results rest on two tweets, and a few outlier tweets strongly affect totals and averages.
Times are in UTC and may differ from the audience's local time.

Conclusion

The analysis shows that media content is the most reliable way to raise engagement. Media tweets had a higher engagement rate than non-media tweets in every month (5.15% against 2.74% on average), and eight of the ten top tweets included media. Likes make up most interactions, while retweets are rare and declined over the period.

Hashtag tweets are best for driving link traffic and hashtag visibility, while Mixed Content tweets earn more profile clicks. Monday is the most dependable day for media posts, since Friday's strong result depends on a single tweet from 10 July.

Some results should be treated carefully. Only two tweets had app opens, there are only two content categories, and a few outlier tweets strongly affect totals and averages. The recommendations should therefore be tested before major decisions are made. A longer data period with link, content type and user profile fields would allow a more complete analysis.

1. Objective
2. Dataset and cleaning
3. Findings for Tasks 1 to 6
4. Recommendations
5. Limitations
6. Conclusion

## Questions to answer
- Which content category suits traffic, profile discovery and hashtag visibility?
- What are two ways to improve app conversion?
- Which days should media posts be prioritised?
- How did interaction behaviour change from June to August?
- Which were the strongest and weakest months?
- Why did the top three tweets perform well?
