"""
Parsing code is from: https://github.com/Watchful1/PushshiftDumps/blob/master/scripts/single_file.py

Reads through archive file counting the number of posts in each
subreddit using a defaultdict. It saves the result in a pickle
file in ./data/subreddits.pkl.

By summing the dictionary, you can pick up where you left off
by skipping previously processed lines.
"""

import math
import orjson
import zstandard
import os
import json
import sys
from collections import defaultdict
from datetime import datetime as dt
from tqdm import tqdm
import pickle


def save_subreddits(subreddits, file_path="./data/subreddits.pkl"):
    with open(file_path, "wb") as file:
        pickle.dump(subreddits, file)


def read_and_decode(
    reader, chunk_size, max_window_size, previous_chunk=None, bytes_read=0
):
    chunk = reader.read(chunk_size)
    bytes_read += chunk_size
    if previous_chunk is not None:
        chunk = previous_chunk + chunk
    try:
        return chunk.decode()
    except UnicodeDecodeError:
        if bytes_read > max_window_size:
            raise UnicodeError(
                f"Unable to decode frame after reading {bytes_read:,} bytes"
            )
        # log.info(f"Decoding error with {bytes_read:,} bytes, reading another chunk")
        return read_and_decode(reader, chunk_size, max_window_size, chunk, bytes_read)


def read_lines_zst(file_name, max_window_size=2**31):
    with open(file_name, "rb") as file_handle:
        buffer = ""
        reader = zstandard.ZstdDecompressor(
            max_window_size=max_window_size
        ).stream_reader(file_handle)
        while True:
            chunk = read_and_decode(reader, 2**27, (2**29) * 2)

            if not chunk:
                break
            lines = (buffer + chunk).split("\n")

            for line in lines[:-1]:
                yield line, file_handle.tell()

            buffer = lines[-1]

        reader.close()


if __name__ == "__main__":

    SAVE_FREQUENCY = 500_000
    DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"

    subreddits = defaultdict(int)

    file_path = sys.argv[1]

    file_size = os.stat(file_path).st_size

    file_lines = 0
    file_bytes_processed = 0

    created = None

    bad_lines = 0

    progress_bar = tqdm(
        total=file_size,
    )

    for line, file_bytes_processed in read_lines_zst(file_path):

        progress_bar.update(file_bytes_processed - progress_bar.n)

        try:
            post = orjson.loads(line)

            created = dt.fromtimestamp(post["created_utc"])

            subreddits[post["subreddit"]] += 1
        except KeyboardInterrupt:
            save_subreddits(subreddits)
            break
        except (KeyError, orjson.JSONDecodeError):
            bad_lines += 1

        file_lines += 1

        if file_lines % SAVE_FREQUENCY == 0:
            progress_bar.set_description(
                f"{created.strftime(DATETIME_FORMAT)} | {file_lines:,} lines | {bad_lines:,} bad lines | {len(subreddits):,} subreddits"
            )
            save_subreddits(subreddits)

    progress_bar.close()

    save_subreddits(subreddits)
    print(
        f"{created.strftime(DATETIME_FORMAT)} | {file_lines:,} lines | {bad_lines:,} bad lines | {len(subreddits):,} subreddits"
    )
