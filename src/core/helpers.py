from app_settings.constants import BYTES_IN_MIB, BITS_IN_MEGABIT


def format_result(
    url: str,
    request_count: int,
    total_elapsed_seconds: float,
    total_downloaded_bytes: int,
) -> str:
    """Build console report."""
    average_request_time_seconds = total_elapsed_seconds / request_count
    total_downloaded_mib = total_downloaded_bytes / BYTES_IN_MIB
    speed_mib_per_second = total_downloaded_mib / total_elapsed_seconds
    speed_mbit_per_second = total_downloaded_bytes * 8 / total_elapsed_seconds / BITS_IN_MEGABIT

    lines = [
        "Speed test result",
        f"URL: {url}",
        f"Requests: {request_count}",
        f"Average request time: {average_request_time_seconds:.3f} s",
        f"Downloaded: {total_downloaded_mib:.2f} MiB",
        f"Speed: {speed_mib_per_second:.2f} MiB/s ({speed_mbit_per_second:.2f} Mbit/s)",
    ]

    return "\n".join(lines)
