# `mod-network`

Using archive posts collected by [u/Watchful1](https://www.reddit.com/r/pushshift/comments/1mcw9f5/reddit_commentssubmissions_200506_to_202506/), scan for all subreddits. Put all the subreddits into a singular CSV file in `./data/subreddits.csv`.

[Here's how to read through the ZST file.](https://github.com/Watchful1/PushshiftDumps/blob/master/scripts/single_file.py)

Using the list of subreddits, pull: (1) the list of moderators, (2) the ID, and (3) the subscriber size. Also record when this data was collected under a `timestamp` column.

```csv
subreddit,id,moderators,subscribers,timestamp
pics,<id>,"<mod-1>,<mod-2>,<mod-3>",<subscribers>,<timestamp>
```

## Notes

1. Package to visualize the moderation graph: https://github.com/vasturiano/force-graph?tab=readme-ov-file
1. [trendingtattler](https://www.reddit.com/user/trendingtattler/): Bot that comments whether a post had made it onto r/popular.

## Previous Efforts

1. July 10, 2013 [Visualization](https://tz18.github.io/interlockingmoderatorship/displaymods/index.html), [GitHub Repository](https://github.com/tz18/interlockingmoderatorship), [Write Up](https://www.reddit.com/r/TheoryOfReddit/comments/1i0e1c/analysis_and_visualization_of_the_more_full/)
1. March 10, 2025 - [Picture from u/The_IT_Dude with 500 subreddits](https://www.reddit.com/r/dataisbeautiful/comments/1j8a02c/oc_visualization_of_subreddit_moderation_team/)
