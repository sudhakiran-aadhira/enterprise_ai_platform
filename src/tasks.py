from src.celery_app import celery_app


@celery_app.task
def process_background_task(message: str):
    return {
        "status": "success",
        "message": f"Background task completed: {message}"
    }