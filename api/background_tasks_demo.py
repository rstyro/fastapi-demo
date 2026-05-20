from fastapi import APIRouter,BackgroundTasks,Depends
from base.response import ok


router = APIRouter()

def write_notification(email: str, message: str):
    with open("log.txt", "w") as f:
        f.write(f"notification for {email}: {message}\n")

@router.post("/send-notification/{email}")
async def send_notification(email: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(write_notification, email, "some notification")
    return ok({"Notification sent in the background"})




def write_log(message: str):
    with open("log.txt", "a") as log:
        log.write(f"{message}\n")

def get_query(background_tasks: BackgroundTasks, q: str | None = None):
    if q:
        background_tasks.add_task(write_log, f"found query: {q}\n")
    return q

@router.post("/send-notification")
async def send_notification(background_tasks: BackgroundTasks,q: str = Depends(get_query)):
    print(f"q={q}")
    background_tasks.add_task(write_log, f"notification sent\n")
    return ok(q)