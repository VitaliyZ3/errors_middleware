import httpx
from src.posts import exception

async def get_posts_http():
    posts_url = "https://jsonplaceholder.typicode.com/posts"
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(posts_url)
            fetched_data = response.json()
            raise httpx.ConnectError("sdads")
    except httpx.ConnectError:
        raise exception.ConnectionPostsError()
    except httpx.HTTPError:
        raise exception.BasePostsError()

    if len(fetched_data) == 0:
        raise exception.EmptyDataPostsError(0)

    return fetched_data