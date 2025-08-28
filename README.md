# `mod-network`

Using archive posts collected by [u/Watchful1](https://www.reddit.com/r/pushshift/comments/1mcw9f5/reddit_commentssubmissions_200506_to_202506/), scan for all subreddits. Put all the subreddits into a singular CSV file in `./data/subreddits.csv`.

[Here's how to read through the ZST file.](https://github.com/Watchful1/PushshiftDumps/blob/master/scripts/single_file.py)

Using the list of subreddits, pull: (1) the list of moderators, (2) the ID, and (3) the subscriber size. Also record when this data was collected under a `timestamp` column.

```csv
subreddit,id,moderators,subscribers,timestamp
pics,<id>,"<mod-1>,<mod-2>,<mod-3>",<subscribers>,<timestamp>
```
