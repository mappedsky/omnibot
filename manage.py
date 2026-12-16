#!/usr/bin/env python
import gevent.monkey

gevent.monkey.patch_all()

import click  # noqa:E402

from omnibot.scripts.utils import create_sqs_queue  # noqa:E402
from omnibot.scripts.omniredis import purge_redis  # noqa:E402


@click.group()
def cli():
    pass


cli.add_command(create_sqs_queue, name="create-queues")
cli.add_command(purge_redis, name="purge-redis")

if __name__ == "__main__":
    cli()
