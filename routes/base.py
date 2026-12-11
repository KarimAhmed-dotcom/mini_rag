from fastapi import APIRouter
import os

base_router=APIRouter(
    prefix='/api/v1',
    tags=['api_v1']
)

@base_router.get('/')
async def Welcome():

    return {
        "name":os.getenv('APP_NAME'),
        "version":os.getenv('APP_VERSION')
    }