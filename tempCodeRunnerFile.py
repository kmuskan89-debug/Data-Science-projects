
# #Q3 Which team won the most matches?
# matchSeries=df['match_winner'].value_counts()
# sns.barplot(x=matchSeries.index, y=matchSeries.values)
# plt.tight_layout()
# plt.show()

# #Q4 Toss Decision Trends
# sns.countplot(x=df['toss_decision'])
# plt.title("Toss decision trends")
# plt.show()

# #Q5 Toss Winner vs Match Winner
# sns.jointplot(x='toss_winner' ,y='match_winner', data=df, palette='rainbow')
# plt.show()

# #Q6 How do teams win? (Runs vs Wickets)
# sns.countplot(df['won_by'], palette='rainbow')
# plt.title('WON BY')
# plt.show()

# #Key Player Performances

# # Q1 Most "Player of the Match" Awards
# count=df['player_of_the_match'].value_counts().head(10)
# sns.barplot(x=count.index, y=count.values, palette= 'rainbow')
# plt.title('Players of the match')
# plt.show()