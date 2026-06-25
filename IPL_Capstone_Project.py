# IPL 2022 Capstone Project
# The Indian Premier League (IPL) is a professional T20 cricket league in India, featuring franchises representing cities. This project explores IPL 2022 match-level data to derive meaningful insights and understand match outcomes, player performances, and team dynamics.

# These are some of the important columns that we'll focus on for meaningful insights in this project.

# column names: Variable Type

# date : string
# venue : string
# stage : string
# team1 : string
# team2 : string
# toss_winner : string
# toss_decision : string
# first_ings_score : integer
# second_ings_score : integer
# match_winner : string
# won_by : string
# margin : integer
# player_of_the_match : string
# top_scorer : string
# highscore : integer
# best_bowling : string
# best_bowling_fgure : string
# gure : string




import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df= pd.read_csv('IPL.csv')
# print(df.head())

#Q1 Check the size of rows and columns of the dataset
print('The rows in the dataset are : ' , df.shape[0] , "and the columns in the dataset are : ", df.shape[1])

#Q2 Now let's see how many columns have null values in total.
print(df.isnull().sum())

#Q3 Which team won the most matches?
matchSeries=df['match_winner'].value_counts()
sns.barplot(x=matchSeries.index, y=matchSeries.values)
plt.show()

#Q4 Toss Decision Trends
sns.countplot(x=df['toss_decision'])
plt.title("Toss decision trends")
plt.show()

#Q5 Toss Winner vs Match Winner
sns.jointplot(x='toss_winner' ,y='match_winner', data=df, palette='rainbow')
plt.show()

#Q6 How do teams win? (Runs vs Wickets)
sns.countplot(df['won_by'], palette='rainbow')
plt.title('WON BY')
plt.show()

#Key Player Performances

# Q1 Most "Player of the Match" Awards
count=df['player_of_the_match'].value_counts().head(10)
sns.barplot(x=count.index, y=count.values, palette= 'rainbow')
plt.title('Players of the match')
plt.show()

#Q2 Top scorers
topScorer= df['top_scorer'].value_counts().head(10)
sns.barplot(x=topScorer.index, y= topScorer.values)
plt.title('Top scorers of the match')
plt.show()

#Q3 10 Best bowling figures
df[df['highest_wicket']== df['highest_wicket'].max()][['best_bowling', 'best_bowling_figure']]

