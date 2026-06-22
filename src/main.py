import sys

import httpx

from app_settings.config import settings
from services.speed_meter import SpeedMeterService


def main() -> None:
    """Run speed test."""
    speed_meter_service = SpeedMeterService()

    try:
        report = speed_meter_service.measure(settings.IMAGE_URL, settings.REQUEST_COUNT)
    except (httpx.HTTPError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        raise SystemExit(1)

    print(report)


if __name__ == "__main__":
    main()
