#!/usr/bin/env python3
from datetime import datetime, timedelta
import platform
import time

import psutil
from rich.console import Console
from rich.live import Live
from rich.panel import Panel
from rich.table import Table


def format_bytes(size: float) -> str:
    """Convert bytes to a human-readable string."""
    for unit in ["B", "KB", "MB", "GB", "TB", "PB"]:
        if size < 1024.0:
            return f"{size:,.1f} {unit}"
        size /= 1024.0
    return f"{size:.1f} PB"


def format_timedelta(td: timedelta) -> str:
    days = td.days
    hours, remainder = divmod(td.seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    parts = []
    if days:
        parts.append(f"{days}d")
    if hours:
        parts.append(f"{hours}h")
    if minutes:
        parts.append(f"{minutes}m")
    parts.append(f"{seconds}s")
    return " ".join(parts)


def get_system_stats() -> dict:
    cpu_percent = psutil.cpu_percent(interval=0.5)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("/")
    uptime = datetime.now() - datetime.fromtimestamp(psutil.boot_time())

    return {
        "cpu_percent": cpu_percent,
        "cpu_cores": psutil.cpu_count(logical=True),
        "memory_total": memory.total,
        "memory_used": memory.used,
        "memory_percent": memory.percent,
        "disk_total": disk.total,
        "disk_used": disk.used,
        "disk_percent": disk.percent,
        "uptime": uptime,
        "platform": platform.platform(),
    }


def make_table(stats: dict) -> Table:
    table = Table(title="System Monitor", expand=True, box=None)
    table.add_column("Metric", style="bold cyan", no_wrap=True)
    table.add_column("Value", style="bold white")

    table.add_row("Platform", stats["platform"])
    table.add_row("CPU Usage", f"{stats['cpu_percent']:.1f} %")
    table.add_row("CPU Cores", str(stats["cpu_cores"]))
    table.add_row(
        "RAM",
        f"{format_bytes(stats['memory_used'])} / {format_bytes(stats['memory_total'])} ({stats['memory_percent']:.1f} %)",
    )
    table.add_row(
        "Disk /",
        f"{format_bytes(stats['disk_used'])} / {format_bytes(stats['disk_total'])} ({stats['disk_percent']:.1f} %)",
    )
    table.add_row("Uptime", format_timedelta(stats["uptime"]))

    return table


def main() -> None:
    console = Console()
    with Live(console=console, refresh_per_second=1, screen=True) as live:
        while True:
            stats = get_system_stats()
            table = make_table(stats)
            panel = Panel(table, title="Rich Terminal Dashboard", border_style="green")
            live.update(panel)
            time.sleep(1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
