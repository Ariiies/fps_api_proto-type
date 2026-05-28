import os
import logging
import logging.handlers

def configure_logging(debug: bool) -> None:
    """
    Global config logger for the api
    """
    # Ensure the logs directory exists to avoid crashes
    os.makedirs("logs", exist_ok=True)

    # log format with timestamp, level, logger name and message
    fmt = logging.Formatter(
        fmt="%(asctime)s  %(levelname)-8s  %(name)s — %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    # console handler
    console = logging.StreamHandler()
    console.setFormatter(fmt)

    # rotating file handler — 1 MB per file, keeps 3 backups
    file_handler = logging.handlers.RotatingFileHandler(
        filename="logs/fps_api.log",
        maxBytes=1 * 1024 * 1024,   # 1 MB
        backupCount=3,
        encoding="utf-8",
    )
    file_handler.setFormatter(fmt)

    # Base configuration (Root Logger)
    logging.basicConfig(level=logging.INFO, handlers=[console, file_handler])

    # Silence noisy third-party libraries
    logging.getLogger("watchfiles").setLevel(logging.WARNING)
    logging.getLogger("watchfiles.main").setLevel(logging.WARNING)

    # Promote app loggers to DEBUG if debug mode is active
    if debug:
        # Instead of listing each file, list the main packages.
        # Python applies the level to all sub-modules (e.g., routers.algo, routers, other)
        for package in ("main", "routers", "services", "core"):
            logging.getLogger(package).setLevel(logging.DEBUG)