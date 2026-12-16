import click

import omnibot.services
from omnibot import settings


@click.command()
def create_sqs_queue():
    try:
        sqs = omnibot.services.get_boto_client("sqs", endpoint_url=settings.SQS_URL)
        print(sqs.create_queue(QueueName=settings.SQS_QUEUE_NAME))
    except Exception:
        print("Failed to create queue")
        raise SystemExit(1)
