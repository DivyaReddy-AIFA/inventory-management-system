import time


async def log_requests(
    request,
    call_next
):

    start = time.time()

    response = await call_next(
        request
    )

    duration = time.time() - start

    print(
        {
            "path": request.url.path,
            "status": response.status_code,
            "duration": duration
        }
    )

    return response