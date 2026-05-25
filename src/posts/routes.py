from fastapi import APIRouter
from src.posts.services import get_posts_http

posts_router = APIRouter()

@posts_router.get("/posts")
async def get_posts():
    return await get_posts_http()




