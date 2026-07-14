# import argparse
import os

from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


class Youtube:
    def __init__(self) -> None:
        self.DEVELOPER_KEY = os.environ.get("YOUTUBE_API_KEY")
        self.YOUTUBE_API_SERVICE_NAME = "youtube"
        self.YOUTUBE_API_VERSION = "v3"

    def search(self, query:str, max_results: int = 10):
        """Search videos from YouTube"""
        if not self.DEVELOPER_KEY:
            raise RuntimeError(
                "Set the YOUTUBE_API_KEY environment variable before running this script."
            )

        youtube = build(
            self.YOUTUBE_API_SERVICE_NAME,
            self.YOUTUBE_API_VERSION,
            developerKey=self.DEVELOPER_KEY,
        )

        try:
            search_response = (
                youtube.search()
                .list(q=query, part="id,snippet", type="video", maxResults=max_results)
                .execute()
            )
            return search_response

        except Exception as e:
            return f"error {e}"
