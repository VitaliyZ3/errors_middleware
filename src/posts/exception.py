class BasePostsError(Exception):
    error_code: str = "POSTS_API_ERROR"

    def __str__(self):
        return f"Something happen during with Posts API data fetching"

class ConnectionPostsError(BasePostsError):
    error_code: str = "POSTS_CONNECTION_ERROR"

    def __str__(self):
        return f"Error with connection to Posts API service"

class EmptyDataPostsError(BasePostsError):
    error_code: str = "EMPTY_DATA"

    def __init__(self, data_count):
        self.data_count = data_count

    def __str__(self):
        return f"Posts API returned empty data"
